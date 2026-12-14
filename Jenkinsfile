pipeline {
  agent any

    environment {
    IMAGE_NAME = 'inventario-express'
    IMAGE_TAG  = "${env.BUILD_NUMBER}"
    PATH = "C:\\Windows\\System32;C:\\Windows;C:\\Windows\\System32\\Wbem;C:\\Windows\\System32\\WindowsPowerShell\\v1.0;C:\\Users\\ASUS\\AppData\\Local\\Programs\\Python\\Python313;C:\\Users\\ASUS\\AppData\\Local\\Programs\\Python\\Python313\\Scripts;${env.PATH}"
  }

  stages {
    stage('1. Validación del código') {
      steps {
        checkout scm
        bat 'python --version'
        bat 'python -m py_compile src\\app.py'
      }
    }

    stage('2. Instalación de dependencias') {
      steps {
        bat 'python -m venv venv'
        bat 'venv\\Scripts\\pip install -r requirements.txt'
      }
    }

    stage('3. Pruebas automatizadas') {
      steps { bat 'venv\\Scripts\\python -m pytest -v' }
    }

    stage('4. Construcción del proyecto') {
      steps {
        bat 'echo Construyendo Inventario Express version %IMAGE_TAG%'
        bat 'venv\\Scripts\\python -m compileall src'
      }
    }

    stage('5. Imagen Docker (simulada)') {
      steps {
        bat 'echo Simulando: docker build -t %IMAGE_NAME%:%IMAGE_TAG% .'
        bat 'type Dockerfile'
        bat 'echo Imagen %IMAGE_NAME%:%IMAGE_TAG% construida (simulacion)'
      }
    }

    stage('6. Despliegue simulado') {
      steps {
        bat 'echo Desplegando %IMAGE_NAME%:%IMAGE_TAG% en ambiente de pruebas...'
        bat 'echo Simulando: docker run -d -p 5000:5000 %IMAGE_NAME%:%IMAGE_TAG%'
        bat 'echo Version desplegada: %IMAGE_TAG% > DESPLIEGUE_SIMULADO.txt'
        bat 'echo Despliegue simulado finalizado correctamente'
        archiveArtifacts artifacts: 'DESPLIEGUE_SIMULADO.txt'
      }
    }
  }

  post {
    success { echo 'Pipeline completado con éxito' }
    failure { echo 'Pipeline falló: revisar la etapa indicada' }
  }
}