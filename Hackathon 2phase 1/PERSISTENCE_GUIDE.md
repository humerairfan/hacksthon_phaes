# 💾 Data Persistence Feature - User Guide

## 🎉 What's New?

**Your todos are now SAVED permanently!**

- ✅ Data is saved to `todos_data.json` file
- ✅ Todos remain even after closing the application
- ✅ Automatic load on startup
- ✅ No data loss on quit

---

## 🚀 How It Works

### **When You Add/Update/Delete/Complete a Todo:**
- ✅ Data is **automatically saved** to `todos_data.json`
- ✅ File is created in the same directory as the application

### **When You Start the Application:**
- ✅ Data is **automatically loaded** from `todos_data.json`
- ✅ All your previous todos appear instantly
- ✅ You see a message: `[INFO] Loaded X todo(s) from previous session`

---

## 📁 Data File Location

The data file is saved here:
```
C:\Users\DELL\Desktop\Hackathon 2phase 1\todos_data.json
```

### **Example `todos_data.json` Content:**

```json
{
  "todos": {
    "1": {
      "title": "Buy groceries",
      "status": "pending"
    },
    "2": {
      "title": "Write code",
      "status": "complete"
    },
    "3": {
      "title": "Read book",
      "status": "pending"
    }
  },
  "next_id": 4
}
```

---

## 🧪 Test Persistence

### **Test 1: Add and Restart**

```bash
# 1. Run the app
python src/main.py

# 2. Add some todos
1 → "Buy groceries"
1 → "Write code"
1 → "Read book"

# 3. View todos (should show 3 items)
2

# 4. Quit
6

# 5. Run the app AGAIN
python src/main.py

# 6. View todos (should STILL show 3 items!)
2
```

**Expected Result:** All 3 todos appear again! 🎉

---

### **Test 2: Complete and Restart**

```bash
# 1. Mark ID 1 as complete
5 → 1

# 2. Quit
6

# 3. Run app again
python src/main.py

# 4. View todos
2

# Expected: ID 1 should STILL be "complete"
```

---

### **Test 3: Delete and Restart**

```bash
# 1. Delete ID 2
4 → 2

# 2. Quit
6

# 3. Run app again
python src/main.py

# 4. View todos
2

# Expected: ID 2 should be GONE (only 1 and 3 remain)
```

---

## 🔧 Manual Data Management

### **View the Data File:**

Open this file in Notepad or any text editor:
```
C:\Users\DELL\Desktop\Hackathon 2phase 1\todos_data.json
```

### **Backup Your Todos:**

Copy `todos_data.json` to a safe location:
```bash
copy todos_data.json todos_backup.json
```

### **Restore from Backup:**

```bash
copy todos_backup.json todos_data.json
```

### **Reset All Data (Start Fresh):**

Simply delete the file:
```bash
del todos_data.json
```

Then run the app - it will start with an empty todo list.

---

## ⚠️ Important Notes

### **Data is Local:**
- Data is stored on YOUR computer only
- Not synced to cloud
- Not shared with other devices
- File location: Same folder as the app

### **File Encoding:**
- UTF-8 encoding supports **all languages**
- You can use **emoji** in todo titles: 🎉 ✅ 🚀
- Special characters work: à, é, ñ, 中文, العربية

### **Error Handling:**
- If `todos_data.json` is corrupted, app starts fresh
- You'll see: `[WARNING] Could not load data. Starting fresh.`
- Old file is NOT deleted - you can try to fix it manually

---

## 📊 What Gets Saved?

### **Saved Data:**
- ✅ Todo ID
- ✅ Todo title
- ✅ Todo status (pending/complete)
- ✅ Next ID counter (so new IDs don't conflict)

### **NOT Saved:**
- ❌ Creation timestamp (not implemented yet)
- ❌ Last modified timestamp (not implemented yet)
- ❌ User information (single-user app)

---

## 🆚 Before vs After

### **Before (In-Memory Only):**
```
Start app → Add todos → Quit → TODOS LOST ❌
```

### **After (With Persistence):**
```
Start app → Add todos → Quit → Start app → TODOS STILL THERE ✅
```

---

## 🐛 Troubleshooting

### **"Could not load data" Warning:**

**Problem:** File is corrupted or has invalid JSON

**Solution:**
1. Delete `todos_data.json`
2. Start app again (creates fresh file)
3. Re-add your todos

### **"Could not save data" Warning:**

**Problem:** File is read-only or disk is full

**Solution:**
1. Check file permissions
2. Ensure disk has space
3. Try running as administrator

### **Todos Don't Load:**

**Check:**
1. Is `todos_data.json` in the correct folder?
2. Run `python src/main.py` from project root
3. Look for `[INFO] Loaded X todo(s)` message

---

## 🎯 Quick Commands

```bash
# Run the app
python src/main.py

# Check if data file exists
dir todos_data.json

# View data file content
type todos_data.json

# Backup data
copy todos_data.json backup_%date:~-4,4%%date:~-7,2%%date:~-10,2%.json

# Delete all data (start fresh)
del todos_data.json
```

---

## 🚀 What's Next?

Future enhancements:
- 📅 Add due dates
- 🏷️ Add tags/categories
- 🔍 Search functionality
- 📊 Statistics (total, completed, pending)
- ☁️ Cloud sync
- 📱 Mobile app

---

**Your todos are now safe! Close and reopen anytime - they'll always be there.** 💾✨
