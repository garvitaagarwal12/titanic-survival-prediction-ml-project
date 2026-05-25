pipeline {
    agent any

    stages {

        stage('Clone Repository') {
            steps {
                git 'YOUR_GITHUB_REPO_LINK'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t titanic-project .'
            }
        }

        stage('Run Container') {
            steps {
                sh 'docker run -d -p 8501:8501 titanic-project'
            }
        }
    }
}
