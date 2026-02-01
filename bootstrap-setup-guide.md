# 🚀 Bootstrap Setup Guide

## Method 1: CDN (Easiest - Already Added to Your Files)
```html
<!-- Add to <head> -->
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">

<!-- Add before </body> -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
```

## Method 2: Download Bootstrap Files

### Step 1: Download
1. Go to **https://getbootstrap.com**
2. Click **"Download"** button
3. Download **"Compiled CSS and JS"**

### Step 2: Extract
1. Extract the ZIP file
2. You'll get a folder with:
   ```
   bootstrap-5.3.0/
   ├── css/
   │   ├── bootstrap.min.css
   │   └── bootstrap.css
   └── js/
       ├── bootstrap.bundle.min.js
       └── bootstrap.bundle.js
   ```

### Step 3: Copy to Your Project
```bash
# Create bootstrap folder in your project
mkdir bootstrap
# Copy files
copy bootstrap-5.3.0/css/bootstrap.min.css bootstrap/
copy bootstrap-5.3.0/js/bootstrap.bundle.min.js bootstrap/
```

### Step 4: Link in HTML
```html
<!-- Local Bootstrap CSS -->
<link href="bootstrap/bootstrap.min.css" rel="stylesheet">

<!-- Local Bootstrap JS -->
<script src="bootstrap/bootstrap.bundle.min.js"></script>
```

## Method 3: Using Package Managers

### NPM
```bash
npm install bootstrap
```

### Yarn
```bash
yarn add bootstrap
```

## 🎯 Bootstrap Classes Quick Reference

### Grid System
- `container` - Fixed width container
- `container-fluid` - Full width container
- `row` - Horizontal group of columns
- `col-md-6` - Column that takes 6/12 width on medium screens

### Colors
- `text-primary` `text-success` `text-danger` `text-warning`
- `bg-primary` `bg-success` `bg-danger` `bg-warning`

### Spacing
- `m-1` to `m-5` - Margin (1=0.25rem, 5=3rem)
- `p-1` to `p-5` - Padding
- `mt-3` - Margin top, `mb-3` - Margin bottom
- `px-4` - Padding left and right

### Components
- `btn btn-primary` - Primary button
- `card` - Card component
- `navbar` - Navigation bar
- `alert alert-success` - Success alert

### Utilities
- `text-center` - Center text
- `d-flex` - Display flex
- `justify-content-center` - Center flex items
- `rounded` - Rounded corners

## 📁 Recommended Project Structure
```
your-project/
├── index.html
├── css/
│   ├── bootstrap.min.css (if downloaded)
│   └── custom.css
├── js/
│   ├── bootstrap.bundle.min.js (if downloaded)
│   └── custom.js
└── images/
```

## 🔗 Useful Links
- **Official Docs**: https://getbootstrap.com/docs/
- **Examples**: https://getbootstrap.com/docs/5.3/examples/
- **Icons**: https://icons.getbootstrap.com/
- **Themes**: https://themes.getbootstrap.com/