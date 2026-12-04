pipeline {
  agent any
  stages {
    stage('Build') {
      steps {
        sh 'python3 -m py_compile app.py'
      }
    }
    stage('Test') {
      steps {
        sh 'python3 -m unittest discover -v'
      }
    }
    stage('Generate Documentation') {
      steps {
        sh 'doxygen Doxyfile'
        archiveArtifacts artifacts: 'docs/**', allowEmptyArchive: false
      }
    }
    stage('Version Control') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'github-token',
            usernameVariable: 'GIT_USER', passwordVariable: 'GIT_TOKEN')]) {
          sh '''
            git config user.name "jenkins"
            git config user.email "jenkins@local"
            git add docs
            git diff --cached --quiet || git commit -m "Documentacion generada por Jenkins (build ${BUILD_NUMBER})"
            git push https://${GIT_USER}:${GIT_TOKEN}@github.com/hanspwd/Formativa-13-Documentacion.git HEAD:main
          '''
        }
      }
    }
    stage('Deploy') {
      steps {
        sh '''
          mkdir -p despliegue
          cp app.py despliegue/
          python3 -m py_compile despliegue/app.py
        '''
      }
    }
  }
  post {
    success { echo 'PIPELINE COMPLETADO CORRECTAMENTE' }
    failure { echo 'ALERTA: ERROR EN LA EJECUCION DEL PIPELINE' }
  }
}
