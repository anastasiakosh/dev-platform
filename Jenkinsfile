pipeline {
    agent {
        kubernetes {
            yaml """
apiVersion: v1
kind: Pod
spec:
  containers:
  - name: kaniko
    image: gcr.io/kaniko-project/executor:debug
    command: ['sleep']
    args: ['99d']
  - name: kubectl
    image: bitnami/kubectl:latest
    command: ['sleep']
    args: ['99d']
"""
        }
    }
    environment {
        PROJECT_ID = "YOUR_PROJECT_ID"
        IMAGE_NAME = "fastapi-app"
    }
    stages {
        stage('Build & Push to GCR') {
            steps {
                container('kaniko') {
                    sh "/kaniko/executor --context `pwd`/app --destination gcr.io/${PROJECT_ID}/${IMAGE_NAME}:${env.BUILD_NUMBER}"
                }
            }
        }
        stage('Deploy to GKE') {
            steps {
                container('kubectl') {
                    sh "sed -i 's|latest|${env.BUILD_NUMBER}|' k8s/deployment.yaml"
                    sh "kubectl apply -f k8s/namespace.yaml"
                    sh "kubectl apply -f k8s/deployment.yaml"
                    sh "kubectl apply -f k8s/service.yaml"
                }
            }
        }
    }
}
