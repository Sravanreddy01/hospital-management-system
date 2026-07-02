pipeline {
    agent any
    
    environment {
        DOCKER_REGISTRY = 'your-aws-account-id.dkr.ecr.us-east-1.amazonaws.com'
        DOCKER_IMAGE = 'hospital-management-system'
        AWS_REGION = 'us-east-1'
        ECR_REPO = 'hospital-management-system'
        CLUSTER_NAME = 'hospital-cluster'
        SERVICE_NAME = 'hospital-service'
    }
    
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        
        stage('Setup Environment') {
            steps {
                sh '''
                    echo "Setting up Python environment..."
                    python3 -m venv venv
                    source venv/bin/activate
                    pip install --upgrade pip
                '''
            }
        }
        
        stage('Install Dependencies') {
            steps {
                sh '''
                    source venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }
        
        stage('Code Quality Checks') {
            parallel {
                stage('Flake8 Linting') {
                    steps {
                        sh '''
                            source venv/bin/activate
                            flake8 app/ --max-line-length=120 --exclude=venv,migrations
                        '''
                    }
                }
                
                stage('Black Formatting') {
                    steps {
                        sh '''
                            source venv/bin/activate
                            black --check app/
                        '''
                    }
                }
                
                stage('Security Scan') {
                    steps {
                        sh '''
                            source venv/bin/activate
                            pip install bandit
                            bandit -r app/ -f json -o bandit-report.json || true
                        '''
                    }
                }
            }
        }
        
        stage('Unit Tests') {
            steps {
                sh '''
                    source venv/bin/activate
                    export FLASK_ENV=testing
                    pytest tests/ --cov=app --cov-report=xml --cov-report=html --junitxml=test-results.xml
                '''
            }
            post {
                always {
                    junit 'test-results.xml'
                    publishHTML([
                        allowMissing: false,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'htmlcov',
                        reportFiles: 'index.html',
                        reportName: 'Coverage Report'
                    ])
                }
            }
        }
        
        stage('Build Docker Image') {
            steps {
                script {
                    docker.build("${DOCKER_IMAGE}:${BUILD_NUMBER}")
                }
            }
        }
        
        stage('Docker Security Scan') {
            steps {
                sh '''
                    docker pull aquasec/trivy:latest
                    docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
                        aquasec/trivy:latest image ${DOCKER_IMAGE}:${BUILD_NUMBER} \
                        --format json --output trivy-report.json || true
                '''
            }
        }
        
        stage('Configure AWS Credentials') {
            steps {
                withAWS(credentials: 'aws-credentials', region: "${AWS_REGION}") {
                    sh '''
                        aws --version
                        aws ecr get-login-password --region ${AWS_REGION} | \
                            docker login --username AWS --password-stdin ${DOCKER_REGISTRY}
                    '''
                }
            }
        }
        
        stage('Push to ECR') {
            steps {
                withAWS(credentials: 'aws-credentials', region: "${AWS_REGION}") {
                    sh '''
                        docker tag ${DOCKER_IMAGE}:${BUILD_NUMBER} ${DOCKER_REGISTRY}/${ECR_REPO}:${BUILD_NUMBER}
                        docker tag ${DOCKER_IMAGE}:${BUILD_NUMBER} ${DOCKER_REGISTRY}/${ECR_REPO}:latest
                        docker push ${DOCKER_REGISTRY}/${ECR_REPO}:${BUILD_NUMBER}
                        docker push ${DOCKER_REGISTRY}/${ECR_REPO}:latest
                    '''
                }
            }
        }
        
        stage('Deploy to ECS') {
            steps {
                withAWS(credentials: 'aws-credentials', region: "${AWS_REGION}") {
                    sh '''
                        # Update ECS service with new task definition
                        aws ecs update-service --cluster ${CLUSTER_NAME} \
                            --service ${SERVICE_NAME} \
                            --force-new-deployment
                        
                        # Wait for deployment to complete
                        aws ecs wait services-stable --cluster ${CLUSTER_NAME} --services ${SERVICE_NAME}
                    '''
                }
            }
        }
        
        stage('Smoke Tests') {
            steps {
                sh '''
                    # Wait for application to be ready
                    sleep 30
                    
                    # Run smoke tests
                    curl -f http://your-load-balancer-url/health || exit 1
                    curl -f http://your-load-balancer-url/api/v1/status || exit 1
                '''
            }
        }
        
        stage('Database Migrations') {
            steps {
                withAWS(credentials: 'aws-credentials', region: "${AWS_REGION}") {
                    sh '''
                        # Execute database migrations on production
                        aws ecs run-task --cluster ${CLUSTER_NAME} \
                            --task-definition hospital-migration-task \
                            --launch-type FARGATE
                    '''
                }
            }
        }
    }
    
    post {
        success {
            echo 'Pipeline executed successfully!'
            emailext(
                subject: "Jenkins Build Success: ${env.JOB_NAME} - ${env.BUILD_NUMBER}",
                body: """
                    <p>Build successful!</p>
                    <p>Build Number: ${env.BUILD_NUMBER}</p>
                    <p>Build URL: ${env.BUILD_URL}</p>
                    <p>Docker Image: ${DOCKER_REGISTRY}/${ECR_REPO}:${BUILD_NUMBER}</p>
                """,
                to: '${NOTIFICATION_EMAIL}',
                mimeType: 'text/html'
            )
        }
        
        failure {
            echo 'Pipeline failed!'
            emailext(
                subject: "Jenkins Build Failed: ${env.JOB_NAME} - ${env.BUILD_NUMBER}",
                body: """
                    <p>Build failed!</p>
                    <p>Build Number: ${env.BUILD_NUMBER}</p>
                    <p>Build URL: ${env.BUILD_URL}</p>
                    <p>Please check the logs for more details.</p>
                """,
                to: '${NOTIFICATION_EMAIL}',
                mimeType: 'text/html'
            )
        }
        
        always {
            sh '''
                # Cleanup
                docker system prune -f
                deactivate || true
            '''
            archiveArtifacts artifacts: 'test-results.xml,bandit-report.json,trivy-report.json', allowEmptyArchive: true
        }
    }
}
