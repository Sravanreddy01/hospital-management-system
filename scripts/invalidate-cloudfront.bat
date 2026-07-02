@echo off
REM CloudFront Cache Invalidation Script for Windows
REM Invalidates CloudFront cache after deployment

setlocal enabledelayedexpansion

set AWS_REGION=ap-south-1
set DISTRIBUTION_ID=%1

if "%DISTRIBUTION_ID%"=="" (
    echo Usage: %0 ^<distribution-id^>
    echo Distribution ID can be obtained from Terraform outputs
    exit /b 1
)

echo Creating CloudFront invalidation for distribution: %DISTRIBUTION_ID%

REM Create invalidation for all paths
for /f "tokens=*" %%i in ('aws cloudfront create-invalidation --distribution-id %DISTRIBUTION_ID% --paths "/*" --region %AWS_REGION% --query "Invalidation.Id" --output text') do set INVALIDATION_ID=%%i

echo Invalidation created: %INVALIDATION_ID%
echo Invalidation ID: %INVALIDATION_ID%

REM Wait for invalidation to complete
echo Waiting for invalidation to complete...
aws cloudfront wait invalidation-completed --distribution-id %DISTRIBUTION_ID% --id %INVALIDATION_ID% --region %AWS_REGION%

echo Invalidation completed successfully!

endlocal
