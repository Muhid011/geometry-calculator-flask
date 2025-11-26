# INET 4031 Geometry Application

A small Python Flask web app built for INET 4031.  
It’s a simple geometry calculator that can find the volume of cylinders and spheres.

## The "Geometry Calculator"

This project uses [Flask](https://flask.palletsprojects.com/) to show how Python and HTML work together.  
Static HTML templates handle the layout, while Python does the math and sends results back to the browser.

## Dynamic Web Applications

Dynamic web apps mix two types of content:

- **Static content**: HTML files in the `templates/` folder  
- **Dynamic content**: Python functions that run when the user enters values  

Here, Python takes the input, calculates the result, and generates HTML instantly.

## The Webpage

The main file is `GeometryCalcWeb.py`.  
Other key files include:

- `sphere.html` – page for sphere calculations  
- `sphere.py` – math functions for spheres  
- `spheretest.py` – unit tests for sphere functions  

The app lets users pick whether they want to calculate a cylinder or a sphere. After entering values, the result page shows the volume.

## The Code

- `sphere.html` was created by adapting `cylinder.html`  
- `sphere.py` was filled in with formulas for volume and surface area  
- `spheretest.py` was finished with test cases to check the math  
- `GeometryCalcWeb.py` was updated to connect everything and fix small issues
