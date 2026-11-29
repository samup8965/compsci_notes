#### Lecture 1
- Computer Vision:
	- Feature Detection and Matching
	- Looking at applying the theory into various areas
- What is covered
	- Introduction to Computer Vision  
	- Sensing and image formation principles  
	- Fundamental concepts: pixels, image representation and related ideas  
	- Types of visual features: keypoints, edges and others  
	- Feature detection methods (e.g. FAST algorithm)  
	- Feature description techniques (e.g. SIFT algorithm)  
	- Feature matching and tracking approaches

#### Human vs Machine
- We perceive the world using our senses so Vision Hearing Touch Smell Taste
- The perception for a computer can sometimes surpass humans through Infrared Radar Cameras, Lidar
- Hearing is given through -> Microphones, sound sensors, ultrasonic sensors
- Touch -> Pressure sensors, robotic hands with tactile sensors -> limited though compared to humans
- Smell -> Electronic noses, gas sensors, olfactory sensors
- Taste -> Taste sensors, e-tongues
- proprioception this means your bodys ability to sense its own position movement and balance
	- Gyroscopes, accelerometers, motion sensors

#### Visual Sensors
- What is an AI agent?
	- It can be a system or small program that takes input data processes and makes a decision based on that
- What should an AI agent consider to make good action choices
	- Feature detection (or extraction): computations applied to sensor observations. It means pulling out key visual clues from raw data
		- For example if a robots camera takes a picture of a room feature detection might find the edges of a table, the corners of a char
	- Recognition: Labelling images to distinguish between different objects
		- Once features are detected AI tries to label or identify what those features belong to
		- So if the AI uses the deteced edges and shapes to say
			- Thats a chair
			- Thats a human
			- Thats a dog
	- Reconstruction: building a geometric model of the world based on images
		- After recognizing objects, the AI may want to build a 3D understanding of the environment -> figuring out where things are and how far they are

#### Image Formation
- Light is emitted by a source and reflected from an objects surface -> in different directions but some of it goes to the image plane
- A portion of the reflected light is directed towards the sensor, passing through the lens (optics)
- Point on the object is seen on the image plane
- ![](<../Photos/Pasted image 20251112113609.png>)

#### Images
Pixel: Unit used by image sensors to store data
Pixel coordinates: expressed in terms (x,y) starting from the upper left corner
- ![](<../Photos/Pasted image 20251112113953.png>)
- Pixel value: describes intensity or what colour it should be 
- For binary images we have only two colours
	- Black = 0 (no intensity)
	- White = 1 or 255 depending how its stored but this means fully on
- For GrayScale images
	-  Use a single number to represent the intensity
- For Colour images
	- depends on the colour space
- RGB
	- A tuple of three numbers a value for each red,green and blue components up to 0 to 255


#### Depth image
- Provides the depth of an image -> information along the z axis
- Pixel value: represents the distance of the object from a sensor
- RGB-D images: combination of colour (RGB) and depth image
- ![](<../Photos/Pasted image 20251112115722.png>)

#### Feature Detection and Matching
- Techniques we use for example here
	- ![](<../Photos/Pasted image 20251112115905.png>)
	- Panoramic image stitching when you have multiple photos taken from a slightly different positions or angles
	- you need to detect features math features allign the images and stitch seamlessly
	- ![](<../Photos/Pasted image 20251112120138.png>)
		- We find distinctive features
	- We can also use it in this use case
		- ![](<../Photos/Pasted image 20251112120229.png>)
- #### Types of features
	- Keypoint
		- This is distinctive and unique point in the image that distingushes between images
	- Edges
		- have orientation, indicate boundaries
			- Curves
			- Straight line segments
		- These are boundaries where brightness/colour changes sharply
		- So lines or curves showing where the transitions occur
		- ![](<../Photos/Pasted image 20251112120652.png>)
- #### Point features
	- So once you find all the keypoints the next thing you do is either matching or tracking
		- Matching -> independently finding features in all images , then matching them
		- Tracking -> finding features in one image, then tracking them in the others
- #### Stages of Keypoint detection and matching
	- ![](<../Photos/Pasted image 20251112121158.png>)
	- Feature detection (Extraction)
		- Algorithm scans images looking for interesting points
		- like the red boxes on the mountain peak
		- it will output the x,y coords of keypoints in each image
	- Feature Description
		- For each keypoint analyse the region around it and create a unique fingerprint
		- Like creating a detailed description at this point there is a dark area to the left, bright snow above
	- Feature matching
		- Compare descriptions from 1 with descriptions from image 2 to find correspondences
	- Feature Tracking - Alternative to feature matching
		- Instead of searching the entire next image, only search a small area where you expect the feature to move
		- This is much faster! If you know roughly where the camera moved, the feature will not jump far
		- In video frames, if a point was at (100, 200), it's probably around (105, 203) in the next frame, not across the entire image
- #### Finding a good keypoint
	- Its a point of intersection of two or more edges
	- A blob (patch): pattern that differs from its immediate neighbourhood in terms of intensity and colour
- #### Fast Feature Detection -> Corners
	- ![](<../Photos/Pasted image 20251112121957.png>)

- #### Corner detectors and Blob detectors
	- For corners there is FAST and Harris which is not overed
	- The characteristics
		- fast to compute
		- less distictive
		- harder to redetect after large changes in scale and view point
	- For blob detectors
		- Scale Invariant Feature Transform (SIFT)
		- Speeded up Robust features (SURF)
	- These are more distinctive 
	- easier to detect after large changes
	- slower to detect
- #### More on Feature Description
	- Region around each detected feature is converted into a compact descriptor which can be matched against other descriptors
		- Simplest descriptors
			- based on intensity of the pixels in a patch around the feature point
			- errors metrics (sum of squared differences, normalised cross correlation) can be used to compare intensities
			- not invariant to scale and orientation
- #### Example Sift descriptor
	- This creates a mathemtical description of what the area around a keypoint looks like 
	- ![](<../Photos/Pasted image 20251112123144.png>)
	- 1. This is like your window to analyse
	- 2. Calculate orientation and magnitude of gradient
		- gradient is how brightness changes at each pixel
		- magnitude is how strong the change is
		- orientation is which direction the change points
		- Thing of it like this pixel gets brighter toward the upper right
	- 3.
		- As you can see we make the 16x16 into a 4x4
	- 4. For each block we make a histogram with 8 directions bins
		- 0°, 45°, 90°, 135°, 180°, 225°, 270°, 315°)
	- We count how many gradient arrows point each direction weighted by their magnitude
	- We get 8 numbers per block
- The result is a descriptor array
	- 16 subregions and 8 directions so 128 numbers
	- the 128 dimensional vector is the SIFT descriptor

#### Feature matching
- Searching for likely matches (matching descriptors) in a number of images/frames
- Some strategies are Euclidean distance (setting a threshold)
	- ![](<../Photos/Pasted image 20251112124627.png>)
	- Take a keypoint from image 1 with descriptor p
	- Compare it to all keypoints in image 2 using euclidean distance
	- Find the closest match and the lower the value the more similar the descriptors are
	- ![](<../Photos/Pasted image 20251112124943.png>)
- Nearest neighbour
- Nearest neighbour distance ratio NNDR matching


![](<../Photos/Pasted image 20251112125309.png>)
These are the four outcomes for determining if a detected/matched feature actually corresponds to the object you are looking for
This shows a confusion matric which is a table that evaluates classification performance by comparing predicitions against ground truth
![](<../Photos/Pasted image 20251112125847.png>)

![](<../Photos/Pasted image 20251112125419.png>)

![](<../Photos/Pasted image 20251112130504.png>)
- Instead of just finding the nearest match all the time using euclidean distance which many lead to false positives
- We find the two nearest matches and compare them
- **NNDR = d₁/d₂**

Where:

- **d₁** = distance to the **nearest neighbour** (best match)
- **d₂** = distance to the **2nd nearest neighbour** (second-best match)
- The ratio is always between 0 and 1 (since d₁ ≤ d₂)
- #### **Low ratio (close to 0):**

- d₁ is MUCH smaller than d₂
- The best match is way better than the second-best
- **= Good match!** ✓ High confidence
#### **High ratio (close to 1):**

- d₁ and d₂ are similar
- The best match is only slightly better than second-best
- **= Ambiguity!** ✗ Not confident - could be wron
![](<../Photos/Pasted image 20251112130533.png>)


#### Reading - Chapter 7

#### 7.1
- Point features find sparse corresponding locations across different images - essential for understanding how images relate to each other geometrically
- Some advantages of keypoint  matching
	- Works despite clutter and occlusion
	- Handles large scale changes (zoom in/out)
	- Handles large orientation changes (rotation)
- Main appraoches
	- Feature tracking -> covered in lecture
	- Independent Detection + matching
- ![](<../Photos/Pasted image 20251112135125.png>)

Thresholds and errors
- In feature matching where we are comparing the descriptors in pracitce not all matches are correct hence thresholds and matching strategies
- ![](<../Photos/Pasted image 20251112135517.png>)
- If we raise the threshold we get more true positives but also more false positives 
- If you **lower the threshold**, you get fewer false matches _but may miss some real ones_.
- Precision vs recall trade off
- They note that your **matching strategy** depends on your goal:
	- **Image stitching** (like panoramas):  
	    You _know_ the two images overlap, so you can accept more matches and refine them later.
	    
	- **Object recognition** (from a database):  
	    You _don’t know_ if the images are related at all, so you need to be stricter to avoid false matches.

![](<../Photos/Pasted image 20251112140015.png>)
- We have descriptors DA can be comapred to other descriptors in another image say DB or DC
- DA​ (blue, left) is a descriptor from image 1.
- DB​,DC​,DD​,DE​ are descriptors from image 2.
- The distances d1,d2,d1′,d2′d_1, d_2, d_1', d_2'd1​,d2​,d1′​,d2′​ represent **how similar** these descriptors are (smaller = more similar).
- We can have a fixed threshold
	- You decide a distance cutoff shown here by the dashed circle
	- If a candiate descriptor is within that circle you call it a match
		- Problem:
			- If the threshold is too small → you miss true matches (e.g., DA​ fails to match DB​).
			    
			- If it’s too large → you get false matches (e.g., DD incorrectly matches DC​ or DE).
- NN matching
	- - Instead of a fixed radius, you just pick _the closest_ descriptor (smallest distance).
    
- This ensures every feature has a match, but not necessarily a _correct_ one.
    
- Example: DA correctly matches DB​, but DD incorrectly matches DC. 
- Look at the picture te correct matches are DA to DB and DD to DE as these mirror the same points but if we use NN then DD will matched with DC
- NNDR -> Explained in lecture

#### Feature tracking the alternative
- Instead of detecting features _from scratch_ in every frame,  
   we can **detect once, then track those features over time**
#### Comparison
- Instead of finding features like corners or edges in every image separately and then try to match them
- You find strong reliable features once in the first frame then follow where they move in the next frames this is great for video
- good features to track are the same as match

#### How are features tracked
- - n the next frame, you look for the patch (small region) that’s **most similar** to the patch around that feature in the previous frame.
    
- You compare them using something like **sum of squared differences (SSD)** or **normalized cross-correlation (NCC)**.


#### Lecture 2
- ![](<../Photos/Pasted image 20251115150440.png>)
- Can the SIFT algorithm take gradients in each colour channel RGB?
- Classic SIFT converts the image to grayscale so it looks at the intensity of the image not the colour
- Does this because of descriptor size since it stores gradient information in a fixed sized 128 values array if you add extra dimensons for colour gradients it would be much larger
- #### How do we figure out orientation
	- After converting the image to grayscale every pixel has a brightness value
	- You look at the intensities of neighbouring pixels to see how the intensity changes
	- The gradient direction = direction of the biggest change 
		- If the brightness increases the most when you move right then the gradient points right
	- It does one gradient computation per pixel and then it adds into one of the 8 bins and relative to the pixels position determines which box it goes

- ### Visual Odometry
	- Principles of autonomous navigation
	- Key components and pipeline
	- Drift concept and performance impact
- Visual odometry: an AI agent uses visual inputs (camera images) to estimate its position and orientation in space
- ![](<../Photos/Pasted image 20251115152736.png>)
- Autonomous navigation means the robot can
	- Understand where it is in the environment
	- Estimate its pose (position + orientation)
	- Figure out how to move to reach a goal
	- Does this using its sensors -> cameras, wheels, GPS, LIDAR
- The simplest form of navigation is odometry
	- odometry just means measuring the path
- The basic idea
	- If you know how far you have moved and which direction you turned you can estimate your location step by step
- Wheel odometry
	- Before sensors old cars estimated travel distance using wheel rotations 
	- They counted how many times the wheels spun and multiplied that by the circumference of the wheel
	- Robots do the same thing and thats how they know far it has moved forward
- How does it know which direction it turned?
	- Robots with two wheels can detect orientation changes
		- - f the left wheel rotates **more** than the right → the robot has turned **right**
		- If the right wheel rotates **more** than the left → the robot has turned **left**
	- By comparing wheel rotations over time the robot can estimate
		- - How sharply it turned
		- In which direction
		- How much rotation it accumulated
- #### Disadvantages of it
	- works for only wheeled ground vehicles (dosent work for drones as an example)
	- possible error sources: slippage, uneven terrain, slipper floors
	- errors accumulate over time
- Some solutions
	- Equipping the robot with inertial measurment units
	- global positioning systems
	- laser such as LIDAR gives distance to nearby objects
	- visual odometry -> the MAIN solution

#### More on Visual Odometry
- estimates an agents motion relative to a reference frame by observing a sequence of images of its environment
- Better explanation
	- It constantly captures images as it moves
	- It compares each new image with the previous ones
	- it tracks how features move between frames
	- From this, it estimates its own motion
- For visual odometry to work
	- There must be common features visible in consecutive images and if the robot moves too fast the images may not overlap hence we assume sufficient overlap
- Not affected by wheel slippage/uneven terrains
- #### Disadvantages
	- Each motion estimate is slightly imperfect
	- Those small errors accumalate over time
	- This accumalation creates drift
		- drift = the difference between where the robot thinks it is and where it actually is over time
- ![](<../Photos/Pasted image 20251115154921.png>)
- What the robot physically has on it
	- Visual odometry is powerful because it works with a regular RGB camera  and this is called a monocular vision system
		- If the robot has one camera it can still estimate
			- X position
			- Y position
			- Z position
		- However depth cannot be measured from one image so the robot estimates the depth over time by seeing how objects move between frames
	- Stereo camera
		- So having two cameras apart like human eyes
			- Depth can be measured instantly
			- The robot compares the left and right images
			- The difference gives the depth directly
	- Robot has a small onboard computer too 
		- To detect features match them movement stuff
- ![](<../Photos/Pasted image 20251115155509.png>)
- Here we describe how we represent the images a robot collects while it moves so that we can later compute the robots trajectory (its motion path)
- As the robot moves it takes pictures at
	- k = 0
	- k = 1
	- k = 2
	- k = n
- You get a set of images given in the picture under Monocular
- Since the robot has one camera its just a single list of images
- If the robot has two cameras at every step k it takes two images at the same moment
	- one from the left camera
	- one from the right camera
	- Hence we have two set of images
- These are the inputs after this
	- Compare images at time k and k+1
	- Detect feature movement
	- Infer how the robot moved between those times
	- Stitch these motions together to computer the robots trajectory
- ![](<../Photos/Pasted image 20251115161546.png>)
- As the robot moves its camera moves too
- We want to know where the camera is and which direction its facing at every time step
- This includes position (x,y,z) in space and orientation so which way it is pointing
- #### Comparing consecutive time steps
	- At each time step k the camera has a position and orientation
	- To measure motion we compare the current frame k with the previous frame k-1
	- We want to figure out how the camera moved between these two frames
- #### Rigid body transformation
	- The motion of the camera is captured as a rigid body transformation and this combines two types of movement
		- Rotation -> how much the camera changed its orientation (turned left/right/up/down)
		- Translation -> how much the camera moved linearly in 3d space
	- These two together describe the full motion from frame k-1 to frame k
- #### Mathematical representation
	- ![](<../Photos/Pasted image 20251115162211.png>)
	- The Rk describes the cameras orientation
	- the tk describes how far the camera moved in space
	- We use Tk has a shorthand for the transformation from previous frame to current frame

- ![](<../Photos/Pasted image 20251115162425.png>)
- At each step k we have a rigid body transformation Tk that tells us how the camera moved from the previous frame k-1 to the current frame l
- ![](<../Photos/Pasted image 20251115162631.png>)
- If you want to know the robots current position relative to where it started k = 0 you need to accumulate all the transformations 
- Camera pose -> motion from start frame to current frame 
	- to get the camera pose relative to the start you multiple all previous transformations together which gives us the absolute position and orientation of the camera at time k relative to the start

- ![](<../Photos/Pasted image 20251115163007.png>)
- Cn -> represents the camera pose at time n relative to the initial frame (time 0)
- It tells us where the camera is in space and which way it is pointing compared to the starting position
- The initial pose C0 is called the identity transformation (no movement yet)
- #### How to get current camera pose
	- So in my notes above I mentioned way here is another
	- Take the previpus camera Pose and multiply it by the new transformation Tn
- #### How data is structured
	- Tn -> motion from frame n - 1 -> n (relative)
	- Cn -> camera pose at frame n relative to initial pose (absolute)
	- ![](<../Photos/Pasted image 20251115163654.png>)

- ![](<../Photos/Pasted image 20251115163758.png>)
- Again the main task at each time steo k
- Visual odometry uses consecutive images Ik and Ik-1 to determine how the camera has moved
	- It captures a transformation matrix Tk

- ![](<../Photos/Pasted image 20251115164342.png>)
	- Nothing new here really done incrementally notes above cover this

- ![](<../Photos/Pasted image 20251115164414.png>)
- #### Concept of drift
	- Each transformation Tk depends on how accurately features were detected in the current pair of images
		- The catch is 
			- The next transformation Tk+1 depends on the previous steps pose
			- If there was a small error in Tk it propagates to the next step
		- Drift is the accumulation of these small errors over time
			- The robot may think its at one position
			- But in reality it is slightly off
- #### Sources of uncertainty
	- At any camera pose Ck the uncertainty comes from two sources:
		- Uncertainty from previous pose Ck -1
		- Uncertainty from current transformation Tk
	- The total uncertainty at Ck is the combination of both

- ![](<../Photos/Pasted image 20251115165120.png>)
- Everything happens on the robots embedded syste
- Image sequence
	- - The robot takes a **sequence of images** as it moves
	- Images must be **sequential** so features can be compared frame-to-frame
- Feature detection
	- - Detect **keypoints/features** in each image 
	- These are distinctive points the algorithm can track or match
- Feature matching or tracking
	- Discussed in other lecture but quick description
	- **Matching** = “I’ll detect all points in each image and find the correspondences globally”
	- **Tracking** = “I’ll pick points in one image and follow them locally in the next frame”

- ![](<../Photos/Pasted image 20251115165659.png>)
- Motion estimation depends on what kind of sensors your robot has 
	- 2D cameras only get image coordinates
	- Depth camera / stero camera -> get 3D coordinates
- Based on that we can get 
	- 2d -> 2d
		- So both previous and current points are in 2D image coordinates
	- Rest are in picture
	- 3D -> 2D when depth is know for previous frame but feature detection is easier in 2D


- ![](<../Photos/Pasted image 20251115170034.png>)
- This is where you take a sliding window of frames not just the current and previous frame
- Adjust the estimated camera poses and 3D points simultaneously to better fit all observations in that window
- This **refines feature positions** and **reduces accumulated error**, helping to minimize drift

#### Quick view of the whole thing
- ![](<../Photos/Pasted image 20251115171206.png>)


- ![](<../Photos/Pasted image 20251115171255.png>)
- SLAM is covered next week


- Theres a quiz too when revising take a look
