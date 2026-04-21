# 🎓 Certificate Generator

This project generates certificates automatically using a fixed template and an Excel file.


1.Create a folder for given event certificate 

2. Update Excel file (`student.xlsx`)
  Update participant names:
  change the names in the excel sheet

3.changes in code
  Open `index.py` and change:

  A. Change the path of font
    font_name = ImageFont.truetype(r"C:\YOUR FOLDER NAME\Playfair_Display\static\PlayfairDisplay-Regular.ttf", 20)
    font_text = ImageFont.truetype(r"C:\YOUR FOLDER NAME\Playfair_Display\static\PlayfairDisplay-Regular.ttf", 20)

  B. Change the event name 
    event_text = "Your Event Name"

  C.change the image save path
    img.save(f"EVENT NAME certificates/{name}_certificate.png")

  D.change the output path
    os.makedirs("EVENT NAME certificates", exist_ok=True)

## 📁 Project Structure

```text
project/
│
├── index.py
├── template.png
├── student.xlsx
├── fonts/
│   └── PlayfairDisplay-Regular.ttf
```

---

## ⚙️ Setup

### Install required libraries:

bash in terminal
  pip install pandas openpyxl pillow


## ▶️ Run the script

bash
python index.py


## 📂 Output

Certificates will be generated in:

```text
your event certificates/
```

---

## ⚠️ Notes

* Template remains the same
* Font is already included → no installation needed
* Ensure Excel column names are exactly:

  * `Name`
  

---

## 🎯 Summary

For new event:

1. Update Excel file
2. Change event name
3. Run script

Done ✅

---
