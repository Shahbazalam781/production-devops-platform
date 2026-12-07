pipeline {
    agent any

    stages{
        stage('Checkout') {
            steps {
                echo 'Checkout Project Source Code'
                checkout scm
            }
        }
        stage('Project Information'){
            steps {
                echo 'Production DevOps Platform'
                sh 'pwd'
                sh 'ls -la'
            }
        }
        stage('Verify Application') {
            steps {
                echo 'Checkout Flask Application Files'
                sh 'ls -l applications/app/'
                sh 'ls -l applications/tests/'
                sh 'cat applications/requirements.txt'

            }
        }
    }
}