# Password Manager – MVC Learning Project (Python & Tkinter)

This project represents a simple desktop password manager built with Python and Tkinter, designed primarily as a learning project to practice and understand the Model-View-Controller (MVC) architectural pattern. 

It allows you to:

- Create, edit, and delete account entries
- Store account data in a local JSON file
- Encrypt sensitive field (username and password) before saving
- Decrypt data transparently when displaying it in the UI
- Switch between different views (configuration/settings) and modes (light/dark) using a controller-base approach

<br>

## 🖼️ | Preview

![Project Demo](graphics/github-preview-files/pwd-manager-preview.gif)
![Project Views](graphics/github-preview-files/pwd-manager-views-preview.png)

<br>

## 🔐 | Security Note
This project uses symmetric encryption (cryptography.Fernet) to avoid storing credentials in plain text.

Important❗
- The encryption key is stored locally
- No master password is implemented yet
- This project is for learning and demonstration purposes

A master-password-based encryption flow is planned as a future enhancement.

<br>

## 🗝️ | Data Storage
On first start, the `data/` directory is empty.

All files that store data are created automatically inside this directory at runtime.
The files that are going to be stored here are: `accounts.json`, `theme_mode.json`, `crypto.key`" 

No manual setup is required.

Delete all files inside `data/` manually if you like to hard-reset the program.

<br>

## 🛠️ | Technologies & Libraries

- `tkinter` - GUI framework
- `cryptography.fernet` - Symmetric encryption
- `json` - Local data storage
- `os` - File and data management

<br>

## 📁 | Project Structure

- `config/` - All paths required for navigation (save and load files)
- `controller/` - MVC-App-controller / Central Management class
- `data/` - Storage for all saved data
- `graphics/` - Image for add button
- `services/` - Crypto Service and Theme Manager
- `ui/` - GUI Frames, styles and Main Window
- `start.py` - Initializing file
- `requirements.txt` - Python dependencies

<br>

## 🧑‍⚖️ | Credits

- **add-32x32px.png** – Icon by 
  [O.moonstd](https://www.flaticon.com/authors/omoonstd) via 
  [Flaticon](https://www.flaticon.com/free-icons/plus-button)
- The GIF was made using [ezgif](https://ezgif.com/maker)

<br>

## 🚀 | Installation

1. Clone the repository
```
git clone https://github.com/nickw07/password-manager-mvc-learning.git
cd password-manager-mvc-learning
```

2. Recommended: Create a virtual environment and activate it *(Example shows activation in CMD)*
```
python -m venv .venv
```
```
.venv\Scripts\activate.bat
```

3. Install required packages
```
pip install -r requirements.txt
```

4. Run the application (`start.py` in the project folder)
```
python start.py
```

<br>

## 📒 | Notes
- The application was developed using Python 3.13 and PyCharm
- This is an ongoing learning project

<br>

## 🐛 | Bugs
- Feel free to report any bugs