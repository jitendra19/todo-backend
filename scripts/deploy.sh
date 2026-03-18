#!/bin/bash

# FastAPI Todo Management Application - AWS Deployment Script

set -e

# Configuration
STACK_NAME="fastapi-todo-app"
REGION="us-east-1"
ECR_REPOSITORY="fastapi-todo-app"
AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
IMAGE_TAG="latest"

echo "🚀 Starting deployment of FastAPI Todo Management Application..."

# Check if AWS CLI is configured
if ! aws sts get-caller-identity > /dev/null 2>&1; then
    echo "❌ AWS CLI is not configured. Please run 'aws configure' first."
    exit 1
fi

# Build and push Docker image to ECR
echo "📦 Building and pushing Docker image to ECR..."

# Create ECR repository if it doesn't exist
aws ecr describe-repositories --repository-names $ECR_REPOSITORY --region $REGION > /dev/null 2>&1 || \
    aws ecr create-repository --repository-name $ECR_REPOSITORY --region $REGION

# Get ECR login password
aws ecr get-login-password --region $REGION | docker login --username AWS --password-stdin $AWS_ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com

# Build Docker image
docker build -t $ECR_REPOSITORY:$IMAGE_TAG .

# Tag and push to ECR
docker tag $ECR_REPOSITORY:$IMAGE_TAG $AWS_ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/$ECR_REPOSITORY:$IMAGE_TAG
docker push $AWS_ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/$ECR_REPOSITORY:$IMAGE_TAG

echo "✅ Docker image pushed successfully!"

# Deploy CloudFormation stack
echo "☁️  Deploying CloudFormation stack..."

aws cloudformation deploy \
    --template-file aws/cloudformation-template.yaml \
    --stack-name $STACK_NAME \
    --parameter-overrides Environment=production \
    --capabilities CAPABILITY_IAM \
    --region $REGION \
    --tags Project=FastAPI-Todo-App Environment=Production

echo "✅ CloudFormation stack deployed successfully!"

# Get outputs
echo "📋 Getting deployment outputs..."
LOAD_BALANCER_DNS=$(aws cloudformation describe-stacks --stack-name $STACK_NAME --region $REGION --query 'Stacks[0].Outputs[?OutputKey==`LoadBalancerDNS`].OutputValue' --output text)

echo ""
echo "🎉 Deployment completed successfully!"
echo "🌐 Application URL: http://$LOAD_BALANCER_DNS"
echo ""
echo "📝 Next steps:"
echo "1. Wait a few minutes for the ECS service to start"
echo "2. Test the application at the URL above"
echo "3. Use the API endpoints documented in the README"
echo ""
echo "🔧 To update the application:"
echo "1. Make your changes"
echo "2. Run this script again"
echo ""
echo "🛑 To clean up:"
echo "aws cloudformation delete-stack --stack-name $STACK_NAME --region $REGION"