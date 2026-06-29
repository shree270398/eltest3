pipeline {
    agent any

    environment {
        JAVA_IMAGE = "shree270398/java-backend:v1"
        PYTHON_IMAGE = "shree270398/python-frontend:v1"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Java') {
            steps {
                sh 'mvn clean package -DskipTests'
            }
        }

        stage('Build Docker Images') {
            steps {
                sh 'docker build -t $JAVA_IMAGE .'
                sh 'docker build -t $PYTHON_IMAGE ./python-frontend'
            }
        }

        stage('Push Docker Images') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {

                    sh '''
                    echo $DOCKER_PASS | docker login -u $DOCKER_USER --password-stdin

                    docker push $JAVA_IMAGE
                    docker push $PYTHON_IMAGE

                    docker logout
                    '''
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh '''
                kubectl delete deployment java-backend --ignore-not-found=true
                kubectl delete service java-backend --ignore-not-found=true

                kubectl delete deployment python-frontend --ignore-not-found=true
                kubectl delete service python-frontend --ignore-not-found=true

                kubectl create deployment java-backend --image=$JAVA_IMAGE
                kubectl expose deployment java-backend --type=NodePort --port=8080 --target-port=8080

                kubectl create deployment python-frontend --image=$PYTHON_IMAGE
                kubectl expose deployment python-frontend --type=NodePort --port=5000 --target-port=5000
                '''
            }
        }

        stage('Verify') {
            steps {
                sh 'kubectl get deployments'
                sh 'kubectl get pods'
                sh 'kubectl get services'
            }
        }
    }

    post {
        success {
            echo 'Pipeline Completed Successfully!'
        }

        failure {
            echo 'Pipeline Failed!'
        }
    }
}
