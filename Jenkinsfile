pipeline {
    agent any
    
    options {
        skipDefaultCheckout()
    }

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
                sh 'ls -l application/app/'
                sh 'ls -l application/tests/'
                sh 'cat application/requirements.txt'

            }
        }
    }
}