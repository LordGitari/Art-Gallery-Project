# 📚 Day 2: CSS Reference Guide

## 🎨 What Each CSS Element Does:

### **Background & Colors:**
- `background: linear-gradient(45deg, purple, pink, blue)` = Creates a diagonal rainbow background
- `color: white` = Changes text color to white
- `rgba(255, 255, 255, 0.9)` = White color with 90% opacity (slightly see-through)

### **Text Styling:**
- `font-family: Arial, sans-serif` = Changes the font style
- `font-size: 3em` = Makes text 3 times bigger than normal
- `text-align: center` = Centers the text
- `text-shadow: 2px 2px 4px black` = Adds a shadow behind text
- `font-weight: bold` = Makes text thick and bold

### **Box Styling:**
- `padding: 30px` = Adds space INSIDE the box (like cushioning)
- `margin: 20px auto` = Adds space OUTSIDE the box and centers it
- `border-radius: 20px` = Makes corners round instead of sharp
- `max-width: 600px` = Limits how wide the box can get

### **Visual Effects:**
- `box-shadow: 0 10px 30px rgba(0,0,0,0.3)` = Creates a floating shadow effect
- `cursor: pointer` = Changes mouse cursor to a pointing hand
- `transition: all 0.3s ease` = Makes changes happen smoothly over 0.3 seconds

### **Hover Effects:**
- `:hover` = Special rule that activates when mouse touches the element
- `transform: scale(1.1)` = Makes element 10% bigger
- `transform: translateY(-20px)` = Moves element up by 20 pixels

### **Animations:**
- `@keyframes bounce` = Creates a custom animation called "bounce"
- `animation: bounce 2s infinite` = Plays the bounce animation every 2 seconds forever
- `0%, 100%` = Animation at start and end
- `50%` = Animation at middle point

### **Rainbow Text Effect:**
- `linear-gradient(45deg, red, orange, yellow, green, blue, purple)` = Creates rainbow colors
- `-webkit-background-clip: text` = Clips the rainbow to text shape only
- `-webkit-text-fill-color: transparent` = Makes text transparent to show rainbow

## 🎯 CSS Selectors (How to Target Elements):
- `body` = Targets the entire page body
- `h1` = Targets all heading 1 elements
- `.magic-box` = Targets elements with class="magic-box"
- `.hover-me:hover` = Targets .hover-me elements when mouse hovers over them

## 💡 Remember:
- CSS goes inside `<style>` tags in the `<head>` section
- Each CSS rule has a selector and properties in curly braces {}
- Properties are written as `property: value;`
- Classes start with a dot (.) in CSS
- Comments in CSS use /* comment here */