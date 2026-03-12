WhatsApp Bulk Messaging Automation Tool

A Python-based desktop application that allows users to send personalized WhatsApp messages to multiple contacts using an Excel file.

The application uses Selenium to automate WhatsApp Web and Tkinter to provide a simple graphical interface.

Features

Upload Excel contact list

Send personalized messages using templates

Adjustable delay between messages

Automatic message status tracking

Persistent WhatsApp login session

Simple GUI interface

Technologies Used

Python

Selenium

Pandas

Tkinter

OpenPyXL

WebDriver Manager

Project Structure
whatsapp_auto/
│
├── main.py
├── whatsapp_service.py
├── excel_service.py
├── requirements.txt
├── chrome_profile/
Installation

Clone the repository

git clone https://github.com/yourusername/whatsapp-bulk-sender
cd whatsapp-bulk-sender

Create virtual environment

python -m venv venv
source venv/bin/activate

Install dependencies

pip install -r requirements.txt
Excel File Format

The Excel file must contain the following columns:

Name	Phone	Status
John	919876543210	Pending

Only rows with Status = Pending will receive messages.

Usage

Run the application

python main.py

Steps:

Upload Excel file

Write message template

Set delay time

Click Send Messages

Example message template:

Hello {name}, this is a reminder message.

The {name} placeholder will be replaced automatically.

Dependencies

The project uses the following libraries:

selenium

pandas

openpyxl

webdriver-manager

Disclaimer

This project is intended for educational and automation learning purposes. Users should ensure compliance with messaging platform policies before using automation tools.