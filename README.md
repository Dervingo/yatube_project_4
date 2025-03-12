# Project Yatube

### Description
Yatube is a social network designed for sharing and discussing posts. Users can create accounts, post content, comment on others' posts, and follow other users. The platform aims to provide a user-friendly interface for seamless interaction and engagement among users. It is built using Django and follows best practices for web development.

### Technologies used
python version: 3.9.12

Django verison: 2.2.19

### Author project
Buchneva Darya

My GitHub is [here](https://github.com/DARK9DEATH)

## How to Start the Project
Here I will tell you how to launch the project. Commands will be written for Windows only.

### Create the virtual environment
To create a virtual environment, you need to enter the command.

Windows:
```
py -3.9 -m venv .venv 
```
Linux:
```
python3 -m venv .venv 
```
MAC:
```
pythom -3.9 -m venv .venv 
```

### Activate the virtual environment
First, you need to activate the virtual environment in order to continue working with the project.

Windows: 
```
source .venv\Scripts\activate
```
Linux and MAC: 
```
.venv/bin/activate 
```

### Install Dependencies
To activate the project, you need to install the libraries that were used in the project:
```
pip install -r requirements.txt
```

### Server launches
Go to the root of the project
```
cd yatube/
```

### Database Migrations

Make sure to apply database migrations before running the server:
```
python manage.py migrate
```

### Load Fixtures (if needed)

If you want to populate the database with test data, you can load fixtures using:
```
python manage.py loaddata your_fixture_file.json
```

### Run the Development Server

After installing the dependencies and applying migrations, you can run the development server with:
```
python manage.py runserver
```
Open your web browser and go to [Link for further work](http://127.0.0.1:8000/) to access the application.

### Branch Management

Each feature should be developed on a separate branch. To switch to another branch, use the following command:
```
git checkout <branch_name>
```
To merge a branch into the main branch, first switch to the main branch:
```
git checkout main
```
or 
```
git switch -
```
Then, use the merge command:
```
git merge <branch_name>
```