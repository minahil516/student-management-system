
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Set up Python') {
            steps {
                bat '"C:\\Users\\lenovo\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" --version'
                bat '"C:\\Users\\lenovo\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -m venv jenkins-venv'
                bat 'jenkins-venv\\Scripts\\python.exe -m pip install --upgrade pip'
                bat 'jenkins-venv\\Scripts\\python.exe -m pip install -r requirements.txt'
                bat 'jenkins-venv\\Scripts\\python.exe -m pip install pytest'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'jenkins-venv\\Scripts\\python.exe -m pytest tests -v'
            }
        }

        stage('Package Application') {
            steps {
                bat '''
                "C:\\Users\\lenovo\\AppData\\Local\\Programs\\Python\\Python313\\python.exe" -c "import zipfile,pathlib; roots=[pathlib.Path(x) for x in ['application.py','Procfile','requirements.txt','backend','static','templates']]; z=zipfile.ZipFile('StudentManagementSystem.zip','w',zipfile.ZIP_DEFLATED); [z.write(p,p.as_posix()) for r in roots for p in ([r] if r.is_file() else r.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.name != 'students.db']; z.close()"
                '''
            }
        }

        stage('Deploy to AWS') {
            steps {
                withCredentials([[$class: 'AmazonWebServicesCredentialsBinding', credentialsId: 'aws-jenkins']]) {
                    bat '''
                    "C:\\Program Files\\Amazon\\AWSCLIV2\\aws.exe" sts get-caller-identity --region ap-southeast-2

                    for /f "delims=" %%B in ('"C:\\Program Files\\Amazon\\AWSCLIV2\\aws.exe" elasticbeanstalk create-storage-location --region ap-southeast-2 --query S3Bucket --output text') do set EB_BUCKET=%%B

                    "C:\\Program Files\\Amazon\\AWSCLIV2\\aws.exe" s3 cp StudentManagementSystem.zip s3://%EB_BUCKET%/StudentManagementSystem-%BUILD_NUMBER%.zip --region ap-southeast-2

                    "C:\\Program Files\\Amazon\\AWSCLIV2\\aws.exe" elasticbeanstalk create-application-version --application-name StudentManagementSystem --version-label jenkins-%BUILD_NUMBER% --source-bundle S3Bucket=%EB_BUCKET%,S3Key=StudentManagementSystem-%BUILD_NUMBER%.zip --region ap-southeast-2

                    "C:\\Program Files\\Amazon\\AWSCLIV2\\aws.exe" elasticbeanstalk update-environment --environment-name StudentManagementSystem-env --version-label jenkins-%BUILD_NUMBER% --region ap-southeast-2
                    '''
                }
            }
        }
    }
}
