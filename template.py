import os
from pathlib import Path
import logging 

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]:%(message)s:')
# This code is used to configure logging in Python. It tells Python how to display log messages in your application.
# 1. What is logging?
# Python's logging module helps you track what is happening inside your application.

# For example:
# - Application started.
# - Database connected.
# - API request received.
# - Document uploaded.
# - An error occurred.
# Instead of using print() everywhere, you can use logging.
# 2. What is level=logging.INFO?
# Python has five commonly used logging levels:
# Level	Purpose
# DEBUG	Detailed debugging information
# INFO	General application information
# WARNING	Something unexpected happened
# ERROR	An operation failed
# CRITICAL	A serious application failure

# What is format?
# format='[%(asctime)s]:%(message)s:'
# It defines how each log message should look.
# Format variable	Meaning
# %(asctime)s	Date and time of the log
# %(message)s	Actual log message

# logging.info("Application started")
# [2026-11-29 22:30:00,123]:Application started:
# 


list_of_files=[
    "src/__init__.py",
    "src/helper.py",
    "src/prompt.py",
    ".env",
    "setup.py",
    "app.py",
    "research/trials.ipynb"
]


for filepath in list_of_files:
    filepath=Path(filepath)
    filedir,filename=os.path.split(filepath)

    if filedir !="":
        os.makedirs(filedir,exist_ok=True)
        logging.info(f"Creating directory; {filedir} for the file:{filename}")

    if(not os.path.exists(filepath)) or (os.path.getsize(filepath)==0):
        with open(filepath, "w") as f:
            pass
            logging.info(f"creating empty file:{filepath}")
    else:
        logging.info(f"{filename} is already exists")        

