from setuptools import find_packages,setup

setup(
   name='Generative AI Project',
   version='0.0.0',
   author='Alok Kumar',
   author_email='alok@gmail.com',
   packages=find_packages(),
   install_requires=[]

)



# Yes! setup.py is conceptually similar to package.json in Node.js, but they are not exactly the same.

# Both define project metadata and help manage dependencies and package installation.
# 1. Comparison
# Python (setup.py)	Node.js (package.json)
# name	            name
# version	          version
# author	author
# install_requires	    dependencies
# find_packages()	     No direct equivalent
# setuptools	          npm
# pip install -e .	    npm link (roughly similar for local development)



# Example comparison
# Python – setup.py
# from setuptools import setup, 
# find_packagessetup(  
#   name="genai-project",  
#   version="1.0.0",  
#   author="Alok Kumar",   
#  packages=find_packages(),  
#   install_requires=[        "langchain",        "fastapi",        "uvicorn"    ])



# Node.js – package.json
# {
#   "name": "genai-project",
#   "version": "1.0.0",
#   "author": "Alok Kumar",
#   "dependencies": {
#     "express": "^4.0.0",
#     "mongoose": "^8.0.0"
#   }
# }


# 3. Installation comparison
# Python	                       Node.js
# pip install -r requirements.txt	npm install
# pip install -e .	npm link (approximate comparison)
# pip install fastapi	npm install express
# ************************************************************************************************

# setup.py is a Python packaging and configuration file. Its main purpose is to make your Python project installable as a package.
# When working on Generative AI projects with multiple Python modules, setup.py helps Python recognize and install your project packages so you can import them from different locations.


# 1. Why do we need setup.py?Suppose you want to import a function from helper.py inside another Python file.

# Without installing your project as a package, Python might not recognize your project modules depending on where you execute the script.

# Using setup.py, you can install your project in editable mode and make its packages importable.




# 2. Understanding your code
# Let's break down each line.

# 1. Import libraries
# from setuptools import find_packages, setup



# - setuptools: Python library used to build and distribute packages.
# - find_packages(): Automatically discovers Python packages in your project.
# - setup(): Defines your project's packaging configuration.


# Find packages
# packages=find_packages(),

# This is one of the most important lines.

# It automatically discovers Python packages containing __init__.py.

# For example:
# src/
#     genai/
#         __init__.py
#         helper.py
#         components/
#             __init__.py


# It discovers packages such as genai and genai.components, provided the package discovery configuration is appropriate for your directory structure.


# Dependencies
# install_requires=[]

# Defines the Python packages that your project requires to run.

# For example:
# install_requires=[    'langchain',    'langchain-community',    'fastapi',    'uvicorn',    'python-dotenv']
# When someone installs your package, these dependencies can be installed automatically.