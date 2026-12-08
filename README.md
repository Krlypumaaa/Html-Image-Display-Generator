# Html-Image-Display-Generator-
Script that creates html file used to display images as a gallery 

## About
This was my first attempt at a CLI. It isn't perfect and doesn't have cool flags or what not, but its a project I made to figure out a very specific issue of mine and maybe it helps other people.
Also just good to build a small portfolio.

## Features
- Creates a left to right top to bottom gallery of the images in a directory
- Supports
	- .png 
	- jpg
	- jpeg
	- webp
	- gif
	- .mp4
	- mov
- Allows you to add your own custom css designs if you think the default is too boring

## My Favorite Piece of Code
```python
    images = [x for x in os.listdir(path)
    if os.path.isfile(os.path.join(path, x)) and
    x.lower().endswith(('.png', '.jpg', '.jpeg', '.webp', '.gif'))]
```
honestly I just like how it looks with the colors also I think its cool how you can split lines wrapped in a \[\] or (). Pretty aint it.

## Issues
You will have to keep the html file in the same folder as the images and videos, and updating the gallery for new or deleted/moved images is a hassle. Also does not scan subdirectories. 

## Feedback
> *If you have any feedback, Ideas, or criticism, please feel free to start a [Discussion](https://github.com/Krlypumaaa/Html-Image-Display-Generator/discussions)*
