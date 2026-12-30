pipeline {
	agent any
	
	triggers {
		pollSCM('H/2 * * * *')	
	}
	environment {
		IMAGE_NAME = "flask-devops"
		APP_NAME = "flask-development"
		CONTAINER_NAME = "flask-conatiner"
	}

	stages {
	
	stage('Checkout') {
		steps {
			echo 'Checking out source code from Github'
			checkout scm
		}
	}
	
	stage('Build Docker Image'){
		steps {
			sh'''
				docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} .
			'''
		}
	}
	
	stage('Test Application') {
		steps {
			sh '''
				docker run --rm ${IMAGE_NAME}:${BUILD_NUMBER} python -m unittest discover -s tests -v
			'''
		}
	}

	stage('Load Image into Minikube') {
		steps {
			sh '''
				export MINIKUBE_HOME=/home/ubuntu
				minikube image load ${IMAGE_NAME}:${BUILD_NUMBER}
			'''
		}
	}

	stage('Deploy to Kubernetes') {
    		steps {
        		sh '''
            		kubectl apply -f k8s/
            		kubectl set image deployment/flask-deployment flask-container=flask-devops:${BUILD_NUMBER}
            		kubectl rollout status deployment/flask-deployment
        		'''
    		}
	}

	stage('Verify Deployment') {
		steps {
			sh '''
				kubectl get deployments
				kubectl get pods
				kubectl get services

				curl --fail http://127.0.0.1:30080/health
			'''
		}
	}
}

	post {
		success {
			echo 'CI/CD Pipeline completed successfully'
		}
		failure {
			echo 'C/CD Pipeline failed'
		}
		always{
			echo 'Pipeline execution finished'
		}
	}
}
