pipeline {
    agent any
    
    stages {
        stage('Checkout') {
            steps {
                echo 'Récupération du code depuis GitHub...'
            }
        }
        
        stage('Install Dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }
        
        stage('Run Tests') {
            steps {
                sh 'pytest test_calculatrice.py -v'
            }
        }
    }
    
    post {
        always {
            echo 'Build terminé !'
        }
        success {
            echo 'Tous les tests ont réussi 🎉'
        }
        failure {
            echo 'Échec des tests 😞'
        }
    }
}