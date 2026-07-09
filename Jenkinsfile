pipeline {
    agent any

    environment {
        AWS_REGION = 'ap-south-1'
        ECR_REPO = 'hospital-management-system'
        CLUSTER_NAME = 'hospital-management-system-cluster'
        SERVICE_NAME = 'hospital-management-system-service'
        PYTHON_VERSION = 'python3'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Prepare Build Environment') {
            steps {
                sh '''
                    ${PYTHON_VERSION} -m venv venv
                    . venv/bin/activate
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                    if [ -d tests ]; then
                        echo "tests" > .test_dir
                    elif [ -d tests.bak ]; then
                        echo "tests.bak" > .test_dir
                    else
                        echo "tests" > .test_dir
                    fi
                '''
            }
        }

        stage('Continuous Integration Checks') {
            parallel {
                stage('Lint and Format') {
                    steps {
                        sh '''
                            . venv/bin/activate
                            TEST_DIR=$(cat .test_dir)
                            flake8 app/ "$TEST_DIR"/ --max-line-length=120 --exclude=venv,migrations
                            black --check app/ "$TEST_DIR"/
                        '''
                    }
                }

                stage('Unit Tests') {
                    steps {
                        sh '''
                            . venv/bin/activate
                            export FLASK_ENV=testing
                            TEST_DIR=$(cat .test_dir)
                            pytest "$TEST_DIR"/ --cov=app --cov-report=xml --junitxml=test-results.xml
                        '''
                    }
                    post {
                        always {
                            junit allowEmptyResults: true, testResults: 'test-results.xml'
                        }
                    }
                }

                stage('Docker Compose Validation') {
                    steps {
                        sh 'docker compose config --quiet'
                    }
                }

                stage('Terraform Validation') {
                    steps {
                        sh '''
                            cd terraform
                            terraform fmt -check
                            terraform init -backend=false
                            terraform validate
                        '''
                    }
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${ECR_REPO}:${BUILD_NUMBER} .'
            }
        }

        stage('Push Image to ECR') {
            when {
                anyOf {
                    branch 'master'
                    branch 'main'
                }
            }
            steps {
                sh '''
                    AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
                    ECR_REGISTRY=${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com

                    aws ecr describe-repositories --repository-names ${ECR_REPO} --region ${AWS_REGION} >/dev/null 2>&1 || \
                      aws ecr create-repository --repository-name ${ECR_REPO} --region ${AWS_REGION} --image-scanning-configuration scanOnPush=true

                    aws ecr get-login-password --region ${AWS_REGION} | docker login --username AWS --password-stdin ${ECR_REGISTRY}
                    docker tag ${ECR_REPO}:${BUILD_NUMBER} ${ECR_REGISTRY}/${ECR_REPO}:${BUILD_NUMBER}
                    docker tag ${ECR_REPO}:${BUILD_NUMBER} ${ECR_REGISTRY}/${ECR_REPO}:latest
                    docker push ${ECR_REGISTRY}/${ECR_REPO}:${BUILD_NUMBER}
                    docker push ${ECR_REGISTRY}/${ECR_REPO}:latest
                '''
            }
        }

        stage('Check ECR Image Scan') {
            when {
                anyOf {
                    branch 'master'
                    branch 'main'
                }
            }
            steps {
                sh '''
                    aws ecr wait image-scan-complete \
                        --repository-name ${ECR_REPO} \
                        --image-id imageTag=${BUILD_NUMBER} \
                        --region ${AWS_REGION} || true

                    aws ecr describe-image-scan-findings \
                        --repository-name ${ECR_REPO} \
                        --image-id imageTag=${BUILD_NUMBER} \
                        --region ${AWS_REGION} \
                        --query 'imageScanFindings.findingSeverityCounts' \
                        --output table || true
                '''
            }
        }

        stage('Deploy to ECS') {
            when {
                anyOf {
                    branch 'master'
                    branch 'main'
                }
            }
            steps {
                sh '''
                    aws ecs update-service \
                        --cluster ${CLUSTER_NAME} \
                        --service ${SERVICE_NAME} \
                        --force-new-deployment \
                        --region ${AWS_REGION}

                    aws ecs wait services-stable \
                        --cluster ${CLUSTER_NAME} \
                        --services ${SERVICE_NAME} \
                        --region ${AWS_REGION}
                '''
            }
        }

        stage('Publish Static Assets and Invalidate CDN') {
            when {
                anyOf {
                    branch 'master'
                    branch 'main'
                }
            }
            steps {
                sh '''
                    AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
                    STATIC_BUCKET="${ECR_REPO}-static-assets-prod-${AWS_ACCOUNT_ID}"

                    aws s3 sync app/static s3://${STATIC_BUCKET}/static \
                        --delete \
                        --cache-control "public,max-age=31536000,immutable" \
                        --region ${AWS_REGION}

                    DISTRIBUTION_ID=$(aws cloudfront list-distributions \
                        --query "DistributionList.Items[?contains(Comment, '${ECR_REPO}')].Id | [0]" \
                        --output text)

                    if [ "$DISTRIBUTION_ID" != "None" ] && [ -n "$DISTRIBUTION_ID" ]; then
                        aws cloudfront create-invalidation --distribution-id "$DISTRIBUTION_ID" --paths "/*"
                    fi
                '''
            }
        }

        stage('Smoke Test') {
            when {
                anyOf {
                    branch 'master'
                    branch 'main'
                }
            }
            steps {
                sh '''
                    ALB_DNS=$(aws elbv2 describe-load-balancers \
                        --names hospital-management-system-alb \
                        --region ${AWS_REGION} \
                        --query 'LoadBalancers[0].DNSName' \
                        --output text)

                    curl -f http://${ALB_DNS}/health
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'test-results.xml,coverage.xml', allowEmptyArchive: true
            sh 'docker system prune -f || true'
        }
        success {
            echo 'CI/CD pipeline completed successfully.'
        }
        failure {
            echo 'CI/CD pipeline failed. Review the failed stage logs.'
        }
    }
}
