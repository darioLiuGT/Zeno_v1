<!-- Slide number: 1 -->

Stochastic Approximation, Robbins-Monro, and SGD

![```markdown ! Meta AI Logo (https://example.com/meta-ai.png) The image shows the Meta AI logo. The logo consists of a white infinity symbol to the left, next to the text "Meta AI" in large, bold, white letters. The background is black, providing high contrast with the elements in white. The infinity symbol is stylized, resembling an "M" shape, visually linking it to the name "Meta." ``` Logo Description automatically generated](Picture2.jpg)

### Notes:

<!-- Slide number: 2 -->
Matt Feiszli

Insert short bio

Insert photo
Lecturer Introduction

![```markdown ! Meta AI Logo (meta-ai-logo.png) The image is a logo consisting of a stylized symbol followed by the text "Meta AI". The symbol resembles an infinity loop, and it is placed to the left of the text. The entire logo is white and set against a transparent background. The design is minimalistic and modern, indicating a focus on artificial intelligence associated with the Meta brand. ``` Logo Description automatically generated](Picture2.jpg)

### Notes:

<!-- Slide number: 3 -->

![The image is a plot containing two curved lines that appear to represent some kind of mathematical or statistical data. ### Elements: - **Curved Lines**: - The black line starts from the top left and descends steeply to the right. - The blue line follows a similar trajectory but diverges slightly from the black line as it moves from left to right. ### Visual Relationships: - Both lines start at the top-left of the plot and move downward, indicating a decreasing trend. - The blue line seems to track parallel to the black line initially but appears to diverge as it moves across the plot, suggesting a slight change in the trend or model difference. ### Axes: - The image does not display visible axis labels, tick marks, or any numerical values, which makes it difficult to determine the specific variables or units of measurement involved. ### Trends: - Decreasing trend: Both lines exhibit a decreasing pattern from left to right. - Divergence: The blue line shows a slight divergence from the black line towards the bottom right. Overall, the plot suggests a comparative analysis between two datasets or models, with both showing a general decline from left to right. The presence of arrows on the lines may suggest directionality or method of calculation but is not explicitly defined without context. A picture containing chart Description automatically generated](Picture4.jpg)

![```markdown ! Meta AI Logo (https://uploads-your_link_here/) **Description:** - **Logo Symbol:** An abstract, continuous loop symbol resembling an "infinity" or "M" shape on the left. - **Text:** "Meta AI" in bold, white font next to the logo symbol. **Presentation:** - The symbol and text are centrally aligned on a black background. - The use of white text and symbol against a dark background provides high contrast, drawing attention to the branding elements. ``` Logo Description automatically generated](Picture2.jpg)
Recall: Model Fitting by Gradient Descent

### Notes:
OK so remember last time we fit a model to data by gradient descent.  Given some data points (x,y) we can compute the gradient of the loss function L.  The process proceeds as follows.
We make an initial guess for the parameter vector theta, and we iterate until convergence by taking gradient steps. that is, given a stepsize alpha we multiply the gradient by alpha, and subtract this from the current value of theta, to create our next theta.

<!-- Slide number: 4 -->

![```markdown ! Meta AI Logo (Meta_AI_logo.png) ### Description - **Logo Design**: The image features the text "Meta AI" in a clear, bold font. - **Symbol**: To the left of the text, there is a distinctive symbol resembling an infinity loop or an "M." ### Colors and Style - **Color Scheme**: The text and symbol are in white. - **Background**: The background is black, creating a high contrast with the white logo elements. ### Elements and Relationships - **Text and Symbol**: The symbol is positioned to the left of the text, indicating a potential representation of the brand identity or mission. - **Visual Hierarchy**: The combination of the symbol and the bold text aims to create an immediate recognition for branding purposes. ``` Logo Description automatically generated](Picture1.jpg)
Two Common Methods: Batch vs Online Gradient

### Notes:
Now there are many ways of optimizing our parameter theta.
And you can divide the commonly used methods up based on how much data they use before making a step.
So-called batch methods use the entire training set before making updates, Batch methods often also compute a scaling matrix to improve convergence; the inverse Hessian yields Newton’s method, for example.

Online (or “stochastic”) methods use a randomly-chosen subset of data, either a single example or a small mini-batch of examples.  Using mini-batches instead of single examples makes better use of parallel compute (e.g. GPU),  but this doesn’t fundamentally change the algorithm beyond averaging out a little more noise before taking a step.  In general stochastic updates are noisier.

Both update rules can be written using similar formulas; the main difference is how much data is used in computing the gradient.  It’s also common for stochastic methods to use the identity matrix as the scaling matrix, whereas batch methods can compute more sophisticated objects.

<!-- Slide number: 5 -->
Typically,
Batch methods
Converge more quickly (as a function of # of steps)
Have more expensive updates (more data, matrix inversions, etc)

Online methods
Converge slowly, especially near the optimum, due to noise
Have less expensive update rules

![```markdown ! Meta AI Logo (https://example.com/meta-ai-logo) ### Description: - **Logo Design:** - The image contains a logo with an abstract symbol resembling an infinity sign placed before the text "Meta AI". - The logo and text are white in color. - **Background:** - The background is a solid black color. - **Text Elements:** - The text reads: "Meta AI". - "Meta" and "AI" are on the same line and are aligned horizontally. ### Relationships: - The symbol is positioned to the left of the text "Meta AI", acting as a visual emblem. - The combination of the symbol and text suggests branding and is likely used to represent a company or organization related to AI. ### Visual Implications: - The black and white color scheme suggests a modern, sleek, and professional style. - The infinity-like symbol may imply concepts of endless possibilities or innovation within the field of artificial intelligence. ``` (Note: Replace the image link with the actual URL where it is hosted, if available.) Logo Description automatically generated](Picture2.jpg)
Two Common Methods: Batch vs Online Gradient

### Notes:
Batch vs. Online methods tend to have different properties.

Batch methods tend to have more favorable convergence properties, but each step is also more computationally expensive.

Online methods tend to converge more slowly, especially in the late stages, due to the noise in each step.  However, the steps themselves are relatively inexpensive to compute, and you can take more of them for a given compute cost.

<!-- Slide number: 6 -->

![```markdown ! Meta AI Logo (meta_ai_logo.png) - **Logo Description**: - **Symbol**: An infinity-like symbol in white. - **Text**: "Meta AI" is written in white, with "Meta" preceding the infinity symbol and "AI" following it. - **Background**: The background is black, which contrasts with the white logo and text to make them stand out clearly. ``` Logo Description automatically generated](Picture1.jpg)
Model Training with Online Gradient, Revisited

### Notes:
Now, recall the last lecture: we divided our dataset into training, validation, and test splits.

We trained several models with different choices of hyperparameters (e.g. learning rate), and used the validation set to choose the best choices.

Finally, we got our model accuracy by running once on the test set with our best choices.

<!-- Slide number: 7 -->
Optimal hyperparameters and accuracies would be slightly different.
How do we avoid overfitting to one particular choice?

Consider: K-fold cross validation:

Split train data into K subsets.  For each choice of hyperparameters,
Train K models: 1 subset as validation, other K-1 as training data
Combine parameter estimates by averaging

…
1
2
K
3
4

![```markdown ! Meta AI Logo (https://www.example.com/image-path) - **Elements**: - Logo icon on the left: An abstract "M" shape resembling an infinity loop. - Text on the right: "Meta AI" in bold, white font. - **Background**: - Solid black background. - **Color Scheme**: - White logo and text on a black background. - **Design**: - The logo and text are centered horizontally. ``` Logo Description automatically generated](Picture10.jpg)
What if We Rebuilt Train / Test / Val Splits?

### Notes:
Now, what would happen if we did another random partition, i.e. we did a different random assignment of data to training / validation splits?

Well, things would change a bit.  The optimal hyperparameters would be similar (hopefully), but slightly different.  So would model losses and accuracies.
If we choose only one split, we risk overfitting.  Why not try a few different splits?  This is fine (no test data is ever seen).  For example, k-fold cross validation
works by splitting training data into K subsets, and training K models.  Each one uses the k-th subset as validation, and the rest as training.  Finally, you average to get the best choices,
Which you use to evaluate on the test set.
It’s like having K different (but correlated) training sets, and reduces overfitting.

In fact, this is bringing us closer to our true objective…

<!-- Slide number: 8 -->

![```markdown ! Histogram (image.png) ### Description This image is a histogram consisting of blue bars showing the frequency distribution of a dataset. The x-axis appears to represent the range of data values, while the y-axis represents the frequency of occurrences within each range. ### Observations - The tallest bar is near the left side of the chart, indicating a higher frequency of data points in those ranges. - The distribution seems to be skewed to the right, as the bars gradually decrease in height as they move to the right. - There is no visible legend, axis labels, or numeric values given in the chart. ``` Chart, histogram Description automatically generated](Picture6.jpg)

![```markdown ! Graph (Graph.png) This image is a line graph with two prominent peaks. - **Axes**: The chart does not have labeled axes. - **Peaks**: - The first peak is significantly taller and narrower compared to the second peak. - The second peak is wider and shorter than the first one. - **Trend**: - The line begins on the left, rising steeply to the first peak, then sharply descending. - It rises again to reach the second, smaller peak and gradually slopes downwards towards the right. - **Visual**: The graph has a minimalistic style with a simple black line against a white background, enclosed in a thin black border. The graph appears to represent a distribution or a phenomenon with two different modes or events. ``` Rectangle Description automatically generated with low confidence](Picture4.jpg)

![```markdown ! Meta AI Logo (meta-ai-logo.png) The image contains a logo of "Meta AI". It has two main elements: 1. **Logo Symbol**: On the left, there is an abstract infinity symbol or letter "M" represented in white. 2. **Text**: To the right of the symbol, the text "Meta AI" is written in a bold, white font. The background is transparent, allowing the focus to remain on the logo and text. The simplicity of design suggests a modern and minimalist brand identity. ``` Logo Description automatically generated](Picture2.jpg)
Underlying Point: Minimizing an Uncomputable Loss

### Notes:
…and our true objective is actually doing something impossible:  minimizing the expected loss over the true data distribution!

This is a fundamental fact in machine learning.  We can’t compute the true loss.  We only have random samples.

We regard our train, val, and test data as samples from some distribution.  Given a finite set of data points, we can only compute this first expression, the “Empirical loss”

However, what we really want to minimize is the “expected loss” – the limiting case of infinite data, i.e. the expectation over the true distribution (of natural images, natural language, whatever you are modeling).

<!-- Slide number: 9 -->

![```markdown # Histogram Description - **Type:** Histogram - **Axes:** - **X-axis:** No labels or numbers are visible. - **Y-axis:** No labels or numbers are visible. - **Bars:** - Multiple vertical bars, blue in color, representing frequency distribution. - Bar heights vary, with some taller at the left side, gradually decreasing towards the right. - The tallest bars are on the left side, indicating higher frequency. - **Trends:** - There is a skew towards the left. - The frequency decreases as you move towards the right. ``` Chart, histogram Description automatically generated](Picture2.jpg)

![The image shows a histogram with a series of vertical bars. ### Description - **Histogram**: The chart consists of vertical blue bars representing frequency data. - **X-Axis**: No labels are visible, but it typically represents data intervals or bins. - **Y-Axis**: No labels are visible, but it typically represents frequencies or counts. ### Analysis - **Trends**: - The histogram has a skewed distribution, with a larger concentration of data points on the left side. - There is a gradual decrease in frequency as you move to the right. - **Comparisons**: - The tallest bar indicates the interval with the highest frequency. - The bars decrease in height from left to right, showing fewer data points in higher intervals. Without specific labels or values, detailed numerical analysis is not possible. The graph likely represents some real-world interval data with a skewed distribution. Chart, histogram Description automatically generated](Picture5.jpg)

![```markdown ## Histogram Description - **Type:** Histogram - **Visual Elements:** - **Bars:** Blue vertical bars representing frequency distribution. - **Axes:** - **X-Axis:** Represents data intervals (not labeled). - **Y-Axis:** Represents frequency (not labeled). - **Observations:** - The tallest bars are located towards the center of the histogram, suggesting a central peak. - The distribution appears somewhat symmetric, possibly indicating a normal distribution. - Bars taper off as they move away from the center in both directions, forming a bell shape. ``` Chart, histogram Description automatically generated](Picture4.jpg)
…

…
1
2
K
3
4

![```markdown **Image Description: Meta AI Logo** - **Logo Symbol:** An infinity loop resembling the letter "M" in white. - **Text:** "Meta AI" is written in white text. - **Background:** Solid black. - **Design Elements:** The logo and text are centrally aligned, with the infinity loop placed before the text. ``` Logo Description automatically generated](Picture6.jpg)

### Notes:
Note that the empirical loss is a random variable: it’s a function of the random observations – typically it’s a sum of some kind over the training samples.  And if you sample multiple times, you get different sample sets and hence different empirical loss functions.  Each has slightly different optimal solutions.

This is very different from classical optimization, where you observe and directly optimize for the true loss.  We can’t do that in ML.

We can’t compute L_\infty.  Instead we have L_N, which we typically assume is correct on average (i.e. in expectation).  This also applies to minibatch, or per-example losses.  They agree in expectation with L_\infty.

<!-- Slide number: 10 -->

![```markdown ! Meta AI Logo (image.png) This image features the logo of "Meta AI". The logo consists of two main elements: 1. **Symbol**: Positioned to the left, there is an abstract "infinity" symbol that is designed in a smooth, continuous loop. This symbol is stylized in white. 2. **Text**: To the right of the symbol, the text "Meta AI" is displayed in white. The font is simple and modern, complementing the symbol. The background is black, providing a high contrast that makes the white elements stand out prominently. ``` Logo Description automatically generated](Picture2.jpg)

### Notes:
Note that the empirical loss is a random variable: it’s a function of the random observations.  And as a random sum, the central limit theorem applies.  As we get more data, we know the approximation gets better, in the sense of lower variance described by the CLT.

This is very different from classical optimization, where you observe and directly optimize for the true loss.  We can’t do that in ML.

We can’t compute L_\infty.  Instead we have L_N, which we typically assume is correct on average (i.e. in expectation).  This also applies to minibatch, or per-example losses.  They agree in expectation with L_\infty.

<!-- Slide number: 11 -->

![```markdown ! Histogram (attachment:image.png) ### Description This is a histogram with bars representing the frequency of values within specific intervals. ### Axes - **X-axis**: Ranges from 0 to 5 with integer tick marks at every unit increment (0, 1, 2, 3, 4, 5). - **Y-axis**: Ranges from 0.0 to 1.0 with tick marks at every 0.2 increment (0.0, 0.2, 0.4, 0.6, 0.8, 1.0). ### Bars - The tallest bar is at the 0 interval, reaching close to a height of 1.0. - The height of the bars generally decreases as you move from left to right along the x-axis. - There is a noticeable drop in height after the first few bars. - The bars become more sparse and shorter after the x value of 3. ### Trends - The histogram shows a right-skewed distribution with the majority of the data concentrated at the lower end of the x-axis. - The frequency diminishes as the x values increase. ### Relationships - The histogram visualizes the distribution of a data set, indicating that most values are clustered around lower intervals, and fewer values fall into higher intervals. No specific labels or legends are provided. ``` Chart, histogram Description automatically generated](Picture13.jpg)

![```markdown ### Histogram Description - **Type:** Histogram - **Axes:** - **X-axis:** Integer values ranging from 0 to 7, representing discrete categories or bins. - **Y-axis:** Values ranging from 0.0 to 1.0, likely representing frequency or probability density. - **Bars:** - The bar at x=0 has the highest value, close to 0.9. - Bars decrease in height as x-values increase from 0 to 3. - Bars for x-values 4 to 7 are considerably lower, nearly reaching 0. - **Trends:** - The data shows a negative skew, with the majority of frequency clustered at lower x-values. - There is a gradual decrease in the height of bars from left to right. - **Observations:** - The highest frequency/density is at x=0. - Minimal frequency/density from x=4 onwards. ``` Chart, histogram Description automatically generated](Picture15.jpg)

![```markdown ## Histogram Description - **Type**: Histogram - **X-axis**: Ranges from 0 to 6, representing the data bins. - **Y-axis**: Ranges from 0.0 to 0.9, representing the frequency density of the data. - **Data Description**: - The highest bar is at the x-value 0, with a frequency density slightly above 0.8. - Frequency density decreases as the x-value increases, generally showing a descending trend. - Notable drop between x-values 1 and 2. - Minimal frequency density for x-values 3, 4, 5, and 6, indicating fewer occurrences in these ranges. - **Trend**: The histogram shows a right-skewed distribution, with most data concentrated at lower x-values. ``` Chart, histogram Description automatically generated](Picture17.jpg)

![```markdown ! Histogram (#) ### Description - **Type:** Histogram - **X-axis:** Ranges from approximately 0.8 to 1.3 - **Y-axis:** Frequency, ranging from 0 to 7 - **Bars:** Display a symmetric, bell-shaped distribution centered around 1.0 - **Peak:** Highest frequency at 6 occurrences, around 1.0 on the x-axis - **Spread:** Data shows a normal distribution, tapering off symmetrically on both sides - **Notes:** No labels or legends present ``` Chart, histogram Description automatically generated](Picture23.jpg)

![```markdown # Meta AI Logo - **Logo Design**: - The image displays the logo for "Meta AI." - The logo consists of a stylized infinity symbol, followed by the text "Meta AI." - **Color Scheme**: - The logo and text are white against a black background. - **Typography**: - The text uses a sleek, modern sans-serif font. ``` Logo Description automatically generated](Picture3.jpg)
Example: Fitting Models to Exponential Distribution

### Notes:
Each time we sample, this creates a new optimization problem.  Here we’re sampling from the Exponential distribution.  Each of the three datasets in the top row contains 200 samples.  The model has a single parameter, lambda = 1 in this case, and if we fit the model by maximing the likelihood here’s what we get.  Notice the results are slightly different due to random variation in sample sets, and the difference in sample sets creates a slightly different loss function.  Solving the empirical loss gives the results you see here.

Now, below those, we’ve done the same thing 1000 times; we’ve drawn 200 samples and found the optimal parameter.  This is a histogram of the results – notice how the histogram is centered around the true parameter lambda=1, but looks roughly normally-distributed on either side.  As per the previous slide, as the number of samples increases, the distribution will become increasingly normal.  So when you fit a model to a dataset, you should regard the optimal parameters themselves as a draw from a probability distribution.

<!-- Slide number: 12 -->

Stochastic Approximation

![```markdown ! Meta AI Logo (https://path-to-image.com) The image displays the logo for "Meta AI," which consists of a stylized infinity symbol followed by the text "Meta AI" in white. The background is transparent. The infinity symbol is horizontally oriented and connected, serving as a distinctive design element of the logo. The text is in a modern font, aligned to the right of the symbol. ``` Logo Description automatically generated](Picture1.jpg)

### Notes:

<!-- Slide number: 13 -->

![```markdown # Scatter Plot with Regression Line and Confidence Intervals ## Description The image is a plot with a black curve representing a fitted regression line. Surrounding this curve are several lighter purple lines representing confidence intervals. ## Axes - **X-axis:** Ranges from -2 to 4 - **Y-axis:** Ranges from -4 to 4 ## Elements - **Black Curve:** Indicates the main trend or regression line through the data. - **Purple Lines:** Likely represent the confidence intervals around the regression line, indicating the uncertainty of the fit. ## Relationships - The black curve shows a clear increasing trend from left to right, suggesting a positive correlation between the x and y values. - The purple lines are symmetrically distributed around the black curve, widening at the edges, which typically suggests more uncertainty in predictions at the extremes of the data range. ## Observations - The line becomes consistently more horizontal near the top-right, indicating a possible plateau or leveling off in the trend. - Confidence intervals appear wider at the extremes, hinting greater variability or less data to support predictions in those regions. ```](Picture1.jpg)

![```markdown ## Description of the Image ### General Overview The image is a 2D graph featuring contours and vector field arrows. ### Axes - **X-Axis**: Ranges from 0.0 to 4.0 in increments of 0.5. - **Y-Axis**: Ranges from 1.5 to 4.0 in increments of 0.5. ### Contours - Multiple contour lines are shown, mostly in blue. - One of the contour lines is thicker and in black, indicating a special significance or focus. ### Vector Field - Several black arrows are superimposed on the contours. - The arrows display directionality and indicate flow or gradient movement across the graph. ### Relationships - The contour lines possibly represent levels of a scalar field, with tighter spacing indicating greater gradient changes. - The arrows suggest the direction and magnitude of a vector field, which appears to interact with the contours. - The thicker black contour line may represent a critical line or equilibrium path within the field. ### Visual Characteristics - The contour lines curve and follow a similar path, indicating uniformity or symmetry. - The vector arrows generally point upwards and slightly to the left, suggesting the primary direction of flow. ### Noteworthy Observations - The proximity and interaction between vector arrows and contours may signify paths of steepest ascent or descent relative to the contour field. ``` Chart Description automatically generated](Picture3.jpg)

![```markdown ! Meta AI Logo (https://example.com/meta-ai-logo.png) - **Image Description**: The image is a logo featuring a stylized infinity symbol next to the text "Meta AI". The logo and text are white and placed against a black background. - **Logo Elements**: - **Infinity Symbol**: Positioned on the left side, incorporating fluid, curved lines depicting an infinity loop. - **Text**: "Meta AI" is written in a clean, modern sans-serif font. The text is horizontally aligned with the infinity symbol. - **Color Scheme**: The logo uses a minimalist color scheme with white elements on a black background, enhancing visibility and contrast. ``` Logo Description automatically generated](Picture5.jpg)
Stochastic Approximation

### Notes:
This is exactly what stochastic approximation was designed for.  Let’s say you want to find a zero of some function, find theta-star so A(theta-star) = 0.

However, you’re in a situation where all you have are samples of some other function B, which looks like B = A + noise.  (i.e. B is a random variable).

We apply this to our problem by looking for zeros of the gradient; these are local extrema.
A is the gradient of the expected loss; this is what we’d like to minimize.
B is the gradient of the empirical loss; samples of B are what’s available to us.

<!-- Slide number: 14 -->

![```markdown ! Meta AI Logo (https://link-to-image.com) **Description**: The image features the "Meta AI" logo on a black background. The logo consists of a stylized infinity loop symbol on the left, followed by the text "Meta AI" in white, all in a modern sans-serif font. **Visual Elements**: - **Infinity Loop Symbol**: Positioned to the left, stylized to resemble a continuous loop, potentially symbolizing innovation and continuity. - **Text**: The words "Meta AI" are prominently displayed next to the symbol. **Color Scheme**: - **Background**: Black - **Logo and Text**: White No additional graphical elements or data representations are present in this image. ``` Logo Description automatically generated](Picture2.jpg)
Stochastic Approximation

### Notes:
This situation was studied by Robbins and Monro in 1951.  They proved convergence of an iterative stochastic approximation method for root finding.
The update rule is familiar – take a step which depends on your current position, with size controlled by a learning rate; the rate needs to decay in a way that satisfies two conditions.

First, the step sizes need to be large enough to cancel out the noise.
Second, asymptotically they need to decay in order to get convergence.
Typically one chooses steps proportional to 1/j, i.e. step sizes decay like 1 over the step count.

Then the theorem guarantees convergence, if we have a unique root if A is monotone near the root, and the initial guess is in this region.

<!-- Slide number: 15 -->

![```markdown ! Meta AI Logo (link-to-image) The image is a logo for "Meta AI." It features a stylized, continuous loop symbol on the left, which resembles an infinity sign, followed by the text "Meta AI" in a bold, sans-serif font. The design is monochromatic, primarily utilizing white against a dark background, emphasizing clarity and modernity in its aesthetic. - **Symbol**: On the left, an infinity symbol or continuous loop, representing continuity or infinite possibilities. - **Text**: "Meta AI" written in bold, sans-serif font, suggesting a focus on technology and innovation. ``` Logo Description automatically generated](Picture2.jpg)
Stochastic Gradient Descent (SGD)

### Notes:
Stochastic Gradient Descent is the application of this method to optimization: finding zeros of the gradient of our loss.
Robbins-Monro yields an online or minibatch gradient method.

At each step, we randomly choose a minibatch of examples, compute the gradient of the loss wrt these examples, and take a gradient step with a decaying learning rate schedule.

This was first studied in 1952 by Kiefer and Wolfowitz, who were inspired by Robbins-Monro.  Asymptotically this similarly converges locally, e.g. for twice-differentiable losses.
There are many variants, and activity has only increased since the rise of neural networks, which use SGD as the workhorse optimizer.

<!-- Slide number: 16 -->

Without annealing, SGD oscillates near the minimum.

![The image displays a line chart with the following characteristics: - **Axes**: - The x-axis ranges from 0 to 30. - The y-axis ranges from 0.0 to 1.6. - **Data Points and Trends**: - The line appears to start high on the y-axis, around 1.6, and sharply drops toward zero. - It displays a series of oscillations with several peaks and valleys throughout the x-axis. - The line exhibits a noticeable peak around x=5, x=10, x=15, x=20, and x=25. - The overall trend appears to be periodic fluctuations without a clear upward or downward trajectory. - **Visual Characteristics**: - The line is a single, continuous plot. No labels, legends, or additional text are visible on the chart. Chart, line chart Description automatically generated](Picture18.jpg)

![The image appears to be a line graph featuring two sets of lines: - **Blue Curve:** A smooth parabolic curve that opens upwards, likely representing a mathematical function or a trend line. - **Black Lines:** A series of jagged lines with arrows, overlaying the blue curve, possibly representing iterations, paths, or steps along the curve. These black lines converge towards the bottom center of the parabola, suggesting a focus on the vertex or minimum point of the curve. - **Graph Area:** It is enclosed within a rectangular border, with no visible axes or labels present. - **Relationships:** The black lines seem to trace paths towards or along the blue curve, indicating some form of convergence or optimization process. The blue line acts as a reference or guideline for the black lines' trajectory. No axes labels, legend, or numerical values are visible, thus detailed data interpretation is not possible. Chart Description automatically generated with low confidence](Picture16.jpg)

With annealing, it settles into a good solution.

![### Markdown Description of the Line Chart #### Chart Type - **Line Chart** #### Axes - **X-Axis:** Represents a numerical range from 0 to 30, incrementing by steps of 5. - **Y-Axis:** Represents values ranging from 0.00 to 1.75, incrementing by 0.25. #### Data Trend - The line chart starts around 0.75, peaking sharply at approximately 1.75 around the X-axis position 2. - There is a fluctuating downward trend following the peak, hitting noticeable local minima and maxima. - Levels off and stabilizes near Y-axis value of 0.25 as X approaches 30. #### Observations - The line is not smooth, indicating variability in the data set. - The highest point is around X = 2 and Y = 1.75. - There are several peaks and troughs, but each subsequent peak is generally lower than the previous one, showing an overall decrease. This description encapsulates the key features and trends present in the line chart. Chart, line chart Description automatically generated](Picture14.jpg)

![```markdown ! Chart (chart.png) This image displays a line graph within a rectangular border. The graph features: - **Two Lines**: - A **blue curved line** that appears to represent a continuous data trend, likely a quadratic or polynomial distribution, curving downwards and then upwards. - A **black jagged line with arrows** overlaying the blue line on its upward trajectory, indicating data points or observations along the same trend. - **Axes**: There are no visible labels or numerical values on the axes, and no axis markers are present in the graph. Hence, the specific scale and axis titles are unknown. - **Trend**: The blue line starts from the top left, curves downwards to a point, and then curves back upwards, showing a symmetrical U-shape which suggests a parabolic trend. - **Overlapping Sections**: - The black line with arrows closely follows the upward part of the blue line, indicating it may represent some data fitted or predicted on the existing model shown by the blue line. The image lacks a legend, labeled axes, and specifics about data points. The focus seems to be on the visual comparison between the two lines along the x-axis. ``` Shape Description automatically generated](Picture6.jpg)

![The image contains the logo of "Meta AI." - **Logo Symbol:** On the left side, there is a stylized, infinity-shaped symbol. - **Text:** To the right of the symbol, the text reads "Meta AI" in a bold, white font. - **Background:** The background of the image is black, providing strong contrast to the white logo and text. The elements are centered horizontally in the image, creating a balanced and cohesive look. There are no other visual elements or text in the image. Logo Description automatically generated](Picture2.jpg)
Why Anneal the Learning Rate?

### Notes:
Stochastic Gradient Descent is the application of this method to optimization: finding zeros of the gradient of our loss.
Robbins-Monro yields an online or minibatch gradient method.

At each step, we randomly choose a minibatch of examples, compute the gradient of the loss wrt these examples, and take a gradient step with a decaying learning rate schedule.

This was first studied in 1952 by Kiefer and Wolfowitz, who were inspired by Robbins-Monro.  Asymptotically this similarly converges locally, e.g. for twice-differentiable losses.
There are many variants, and activity has only increased since the rise of neural networks, which use SGD as the workhorse optimizer.

<!-- Slide number: 17 -->

![```markdown ! Meta AI Logo (link_to_image) ### Description - **Logo Design**: The image displays the logo of "Meta AI." - **Visual Elements**: - **Symbol**: On the left, there is an abstract, infinity-like symbol rendered in white. - **Text**: To the right of the symbol, the text "Meta AI" appears in bold, white font. - **Background**: The entire image is set against a black background, highlighting the white symbol and text for contrast. ``` Logo Description automatically generated](Picture2.jpg)
Recap: SGD is not Classical Optimization

### Notes:
So let’s pause for a second and recap.

First, SGD is quite different from classical optimization.
In SGD, our data are samples from a random variable, whose law we do not know.
Our true objective is to minimize the expected loss, but we are given only noisy observations.

In classical optimization, you can directly optimize the true objective.  There’s no train/test split, with different data.

Next let’s look at some of the immediate practical consequences.

<!-- Slide number: 18 -->

![```markdown ! Plot with Curves and Arrows (plot.png) - **Curves**: The image contains a smooth blue curve that oscillates in a wave-like manner, rising and falling across the chart. - **Arrows**: Superimposed on the blue curve are several black arrows. These arrows connect a series of points along the curve, illustrating a path or flow following the direction of the curve. - **Points**: Each arrow points from one point to the next, indicating progression or directionality. - **Relationships**: The arrows trace a path following the general trajectory of the blue curve. They suggest a flow or sequence along the curve that aligns with the rise and fall of the wave. - **General Trend**: The blue curve begins with a downward dip, followed by an upward trend, another dip, and then a sharp rise towards the end of the graph. This plot seems to illustrate a directional process or progression along a wavy path, suggesting movement from one stage to another. ``` Chart, line chart Description automatically generated](Picture4.jpg)

![```markdown ### Description of Diagram - **Type:** Line Graph with Vector Path - **Elements:** - **Blue Curve:** A smoothly oscillating line, starting from the left at a low point, then rising and falling in a wave-like pattern. - **Black Arrows:** A series of black arrows beginning at the point where the blue curve reaches a valley. The arrows form an upward path, indicating a trajectory or vector direction that deviates from the main curve. ### Relationships and Analysis - **Path Description:** - The **blue curve** represents a sinusoidal or oscillating trend, initially descending, then ascending, followed by another descent before rising again. - The **black arrows** suggest a separate path or potential change in direction from the main curve, focusing on an upward trend following the second low. - **Interpretation of Elements:** - The black arrows likely indicate a change in direction, optimization path, or an intervention that alters the initial pattern, focusing on rising trajectories following a low point on the blue curve. ``` Chart, line chart Description automatically generated](Picture2.jpg)
Noisy SGD can jump out of minima ‘smaller’ than noise

![The image is a logo composed of two main elements: 1. **Symbol**: An abstract, stylized "infinity" symbol, which appears as a twisted loop or a horizontally oriented number eight. It is white in color. 2. **Text**: The words "Meta AI" are written to the right of the symbol in a clean, sans-serif font. The text is also white. - **Background**: The background is black, providing a high contrast with the white logo and text. - **Layout**: The symbol is on the left, followed by the text to the right in a linear arrangement. The design conveys a modern and sleek aesthetic, likely representing a technological or innovative concept associated with "Meta AI." Logo Description automatically generated](Picture3.jpg)
SGD vs. Batch Gradient: Noise Can Help

### Notes:
First, SGD steps are noisy and tend to wiggle around a lot.  These trajectories are quite different from batch gradient.  The examples here are real gradient descent, one with ideal gradients and another with added mean-zero noise, same learning rate, same initial conditions.

Batch gradient follows the gradient of L_N straight into the nearest local minimum.  It can’t do anything else; it is forced to.

OTOH, the noise in SGD updates behaves like simulated annealing: noisy updates can jump out of small / shallow minima, hopefully into better (deeper) minima.  On the right the trajectory breaks out of the shallow minimum but gets trapped in the deeper one, if the scale of the noise is set correctly.

<!-- Slide number: 19 -->

![```markdown ! Line and Vector Diagram (image.png) ## Description The diagram contains a smooth, wavy blue line with several black vectors overlaid. The blue line represents a continuous curve with varying slopes. It starts from the left side, dips downwards, rises to a peak, descends slightly, and then rises sharply again toward the right side. ### Visual Elements: - **Blue Line:** Represents a smooth curve. - **Black Vectors:** Series of arrows laid along the curve, indicating directionality or gradient along the path of the blue curve. ### Analysis: - **Relationship:** The black vectors seem to represent the tangent or gradient at various points on the blue curve. They appear to indicate the local direction and rate of change of the curve. - **Trends:** - The curve shows an initial downward slope, reaching a low point, then ascends to a peak. - After a small descent, it sharply rises again toward the right side. - **Vector Placement:** - The vectors closest to the horizontal sections of the curve point horizontally. - In steeper sections, they are aligned with the slope of the curve. ``` Chart, line chart Description automatically generated](Picture4.jpg)

![```markdown ! Gradient Descent Visual (gradient_descent.png) ### Description The image is a simple line graph illustrating a gradient descent process on a curve. ### Elements - **Blue Curve**: Represents a smooth, continuous function. It has a sine-wave-like pattern with valleys and peaks. - **Black Arrows**: Indicate the direction and steps of the gradient descent process. They start on the right side of the curve moving downwards along the slope. - **Point Connections**: Each arrow connects different points on the curve, illustrating the iterative nature of gradient descent as it seeks the minimum point on the curve. ### Relationships The blue curve serves as the objective function, while the series of black arrows depict the steps taken by an optimization algorithm (gradient descent) to converge towards a local minimum. The arrows illustrate the direction of steepest descent, reducing the function's value iteratively. ### Interpretations - The arrows reflect how the optimization moves towards a slope minimum of the function. - The trajectory begins at the right side and aims for the curve’s concave up section, indicating a pursuit towards minimizing the function value. ``` Chart, line chart Description automatically generated](Picture2.jpg)

![```markdown ### Image Description - **Background Color**: The background is solid black. - **Logo**: - On the left, there is a stylized white infinity symbol. - **Text**: - To the right of the symbol, the text "Meta AI" is displayed in white. ### Relationships and Layout - The infinity symbol and the text are horizontally aligned and centered vertically. - The white text and logo contrast strongly with the black background, making them highly visible. ``` Logo Description automatically generated](Picture3.jpg)
Analogy: SGD Acts Like Simulated Annealing

### Notes:

OTOH, the noise in SGD updates behaves like simulated annealing: noisy updates can jump out of small / shallow minima, hopefully into better (deeper) minima.  Also, like annealing, we decay the learning rate in the final stage.

One remark: it’s not correct to view batch gradient as not being noisy.  It’s more that the noise is fixed in L_N.  Batch GD converges to a point which depends entirely on the initial guess, and the fixed noise.

<!-- Slide number: 20 -->

![```markdown ! Meta AI Logo (https://upload.wikimedia.org/wikipedia/commons/8/8b/Meta_AI_Logo.png) **Description**: The image displays the Meta AI logo, which consists of a stylized infinity symbol followed by the text "Meta AI" in a bold, white font. The infinity symbol is formed by two loops intersecting to create a smooth, horizontal figure eight. The text is aligned to the right of the symbol. **Color Scheme**: The logo and text are white, set against a transparent background. **Visual Elements & Relationships**: - The infinity symbol is positioned to the left of the text "Meta AI," representing continuity or endlessness. - The bold, modern font of the text reinforces a sense of innovation and technology. ``` Logo Description automatically generated](Picture2.jpg)
SGD vs. Batch Gradient: Practical Considerations

### Notes:
On a practical note, SGD needs less memory, and also has cheaper update steps.  In practice, this also means it sees more examples for a given compute budget.  Given a lot of data, this can bring the loss closer to L_\infty.

Next we’ll compare asymptotic performance of Batch and Stochastic gradient descent, but we’ll need the concepts of convergence rates and convexity first.

<!-- Slide number: 21 -->

Rates of Convergence

![## Description ### Image Content - **Logo**: The image displays a logo. - **Symbol**: On the left, there is an icon resembling an infinity loop or stylized "M" shape. - **Text**: To the right of the symbol, the text reads “Meta AI”. ### Design Elements - **Font and Color**: The text and symbol are white. - **Background**: The background is black, providing a strong contrast to the white logo elements. ### Relationships - The icon and the text are aligned horizontally, suggesting that they are part of a single brand or entity. - The use of the infinity loop or stylized "M" could imply concepts of boundlessness or technology. This image likely represents branding for a division or project within the larger Meta organization. Logo Description automatically generated](Picture1.jpg)

### Notes:

<!-- Slide number: 22 -->

![```markdown ! Meta AI Logo (image.png) - **Logo Description**: The image features the Meta AI logo. - **Elements**: - **Symbol**: An abstract, continuous loop, resembling an infinity symbol or an "M" horizontally placed. - **Text**: To the right of the symbol, the text reads "Meta AI" in a bold, contemporary font. - **Color Scheme**: The logo is in white set against a black background, which provides a high contrast. ``` Logo Description automatically generated](Picture2.jpg)
Rates of Convergence

### Notes:
Let’s assume our sequence theta_n converges to theta-star.  A natural question is “how fast”?

We first compare the ratio of errors at subsequent steps.  If this ratio tends to a value r, then r is called the rate of convergence.

This means asymptotically, each step cuts the error by a factor of r.  For example, 1+2^-j converges to 1, with r=1/2.  This is already fast – each step cuts our error in half.

<!-- Slide number: 23 -->

![### Image Description in Markdown ```markdown ! Meta AI Logo (https://path/to/image.png) The image features the logo of "Meta AI". It consists of a stylized infinity loop symbol followed by the text "Meta AI" in a bold, sans-serif font. The color scheme is predominantly white against a dark background, giving a modern and sleek appearance. ``` - **Symbol**: The infinity loop represents continuity and innovation, forming part of the logo. - **Text**: "Meta AI" accompanies the symbol, reinforcing brand identity. Logo Description automatically generated](Picture2.jpg)
Rates of Convergence

### Notes:

Sometimes things are better.  If instead, raising the denominator to a power p tends to ratio r, then the order of convergence is p (quadratic, cubic, etc)

If convergence is of order p>1, this is even faster.  We raise the previous (small) error to the power p, making it even smaller. Then multiply by r as on previous slide.

Newton’s method converges quadratically, which is considered very fast.

One caution: terminology is not standardized here.  Sometimes you’ll hear ‘rate’ used where we use ‘order’.

<!-- Slide number: 24 -->

![The image displays a logo with two main components: 1. **Symbol:** - An infinity loop-like shape that resembles the letter "M." - Positioned on the left side of the text. 2. **Text:** - The text reads "Meta AI." - It is written in a bold, sans-serif font. - The text is placed immediately to the right of the symbol. The overall design suggests a modern and tech-oriented aesthetic, with both elements centered against a transparent background. Logo Description automatically generated](Picture2.jpg)
Rates of Convergence

### Notes:
On the other hand, some methods converge more slowly.  If r=1, this is called sub-linear convergence.  Gains vanish; each step produces less gain than the previous step.

For example a sequence with error that goes like 1/n converges sublinearly.  It finds the optimum, but slowly.

<!-- Slide number: 25 -->

![```markdown ! Meta AI Logo (https://via.placeholder.com/400x100.png?text=Meta+AI) **Description:** The image displays a logo consisting of two main elements: - **Symbol:** An infinity symbol designed with two loops, resembling an "M" shape, located to the left. - **Text:** The words "Meta AI" are written in a clean, sans-serif font to the right of the symbol. **Color Scheme:** - The logo is in white against a dark background, creating high contrast. **Design Elements:** - The infinity symbol is stylized, possibly representing connections or continuity. - The text "Meta AI" suggests a focus on artificial intelligence as part of the branding. ``` Logo Description automatically generated](Picture2.jpg)
Convergence and Correct Digits

### Notes:
There’s a nice interpretation in terms of number of correct digits (say, in binary or base 10).

Convergence of order p means the number of correct digits increases by a factor of p in each step.

Convergence of order 1?  You get the same number of additional digits each iteration.  E.g. the 2^-n example from earlier gives one more binary digit with each step.

Quadratic convergence, like Newton’s method?  You *double* your significant digits each time.

To connect this to the definition, note that the number of leading zeros is the log of the error (Think of writing the error in scientific notation.)  Then just apply the definition of order of convergence.

<!-- Slide number: 26 -->

![The image is a logo on a black background. It features a stylized, white infinity-like symbol followed by the text "Meta AI" in white. The symbol is to the left of the text. The letters are in a modern sans-serif typeface. The structure is simple and minimalistic, with strong contrast between the white elements and the black background. Logo Description automatically generated](Picture2.jpg)
Recap: Convergence

### Notes:
There’s a nice interpretation in terms of number of correct digits (say, in binary or base 10).

Convergence of order p means the number of correct digits increases by a factor of p in each step.

Convergence of order 1?  You get the same number of additional digits each iteration.  E.g. the 2^-n example from earlier gives one more binary digit with each step.

Quadratic convergence, like Newton’s method?  You *double* your significant digits each time.

To connect this to the definition, note that the number of leading zeros is the log of the error (Think of writing the error in scientific notation.)  Then just apply the definition of order of convergence.

<!-- Slide number: 27 -->

Convex Functions

![```markdown ! Meta AI Logo (meta-ai-logo.png) The image displays the Meta AI logo, which consists of a stylized infinity symbol followed by the text "Meta AI." The infinity symbol appears intertwined and resembles the shape of an "M." The logo is presented in white against a transparent background, suggesting a modern and simplistic design. ``` Logo Description automatically generated](Picture1.jpg)

### Notes:

<!-- Slide number: 28 -->

![```markdown ## Line Graph Description - **Axes**: - The graph has two axes, with arrows indicating positive directions, suggesting typical Cartesian coordinates. The horizontal axis (x-axis) is unmarked and extends from left to right. The vertical axis (y-axis) is unmarked and extends upwards. - **Line**: - A curvy blue line is prominently featured, showing a wave-like pattern. It begins from the lower left, dips slightly, rises to a peak, and then dips again, finally rising sharply towards the upper right. - **Points**: - Two significant red points are marked on the line. - The first red point is located at a local minimum on the left side of the graph. - The second red point is located at a local maximum towards the right end of the graph. - **Dashed Lines**: - Vertical gray dotted lines extend from each red point to the x-axis, indicating the position of these points on the axis. - A gray dashed line is drawn between the two red points, indicating a possible linear approximation or trend between them. - **Trend**: - The dashed line suggests a positive overall trend between the two marked red points, despite the wavy nature of the blue line. The graph likely represents a mathematical or scientific concept where changes in value over a domain are observed, with specific points of interest (red dots) highlighted for emphasis. ``` Chart, line chart Description automatically generated](Picture2.jpg)
Non-convex

![### Image Description The image is a graph displaying a curve with the following components: - **Axes**: - Two perpendicular axes, with the horizontal axis extending from left to right and the vertical axis extending upward. - Both axes have arrows indicating direction, with arrows pointing right on the horizontal axis and upward on the vertical axis. - **Curve**: - A blue curve is plotted, resembling a parabola opening upwards. The curve descends from the top left, reaches a minimum point, then ascends to the top right. - **Points**: - Two red points are marked on the curve. - The first point is near the minimum of the curve on the left. - The second point is higher on the curve to the right. - **Lines**: - A dashed gray line connects the two red points, forming a secant line. - Dashed vertical lines are drawn from each red point to the horizontal axis, indicating their x-coordinate positions. ### Relationships and Trends - The blue curve suggests a function that decreases to a minimum and then increases. - The secant line represents the average rate of change between the two red points. - The vertical distance from each red point to the horizontal axis corresponds to their respective y-values on the curve. Labels or specific numerical values are not provided in the image. Chart, line chart Description automatically generated](Picture4.jpg)
Convex (strictly)

![The image is a logo consisting of two elements: 1. **Symbol**: On the left, there's an abstract symbol that resembles the letter "M" or an infinity sign, depicted in white. 2. **Text**: On the right, there is the text "Meta AI" in white. The background is black, making the white elements stand out prominently. The overall design is minimalistic and modern. Logo Description automatically generated](Picture3.jpg)
Convexity

### Notes:
Now we need to know about convexity.  A convex function satisfies the condition written here, which intuitively means “the line joining any two points on the graph lies above the graph”.

If we say ‘strictly convex’ this means the inequality becomes strict.  E.g. f(x) = abs(x) is convex but not strictly, whereas f(x) = x^2 is strictly convex.

If f is twice-differentiable, there’s an intuitive way to see this: convexity is equivalent to having a non-negative second derivative.

<!-- Slide number: 29 -->

![The image is a chart with the following features: 1. **Axes:** - The chart has two axes: a horizontal axis (x-axis) and a vertical axis (y-axis), both with arrowheads indicating positive directions. 2. **Lines:** - A thick blue line represents a data trend. The line shows an initial downward segment, then rises steadily, and finally increases sharply. - A dashed gray line overlays the middle segment of the blue line, indicating a reference or trend line. 3. **Points:** - Two red points are plotted on the blue line: - The first red point is located at the start of the upward trend from the lowest point. - The second red point is situated at the steep incline's start. - Dotted black vertical lines from the red points extend to the x-axis, likely indicating specific data points or intervals on the axis. The chart appears to illustrate segments of a function or a trend, with points of interest highlighted by the red markers and their corresponding projections onto the axis. Chart, line chart Description automatically generated](Picture2.jpg)
Convex (not strictly)

![```markdown ! Chart (chart.png) The image shows a chart with three curves: 1. **Axes:** - The vertical axis (y-axis) and horizontal axis (x-axis) are both solid black lines. - No labels or scales are present on the axes. 2. **Curves:** - A **blue solid curve** that starts near the origin and rises steeply as it moves to the right, suggesting an exponential growth trend. - A **red dashed curve** that appears to be a wave, starting above the origin, dipping below the x-axis, and then rising again, indicating an oscillating pattern. - A **black solid horizontal line** that runs along the x-axis, serving as a base or reference line. 3. **Relationships:** - The blue curve intersects the red dashed curve once, as the red curve dips and rises. - The black solid horizontal line is used as a baseline, with the red dashed curve fluctuating around it. No text, labels, or additional elements are visible in the image. ``` A picture containing text, sport Description automatically generated](Picture8.jpg)

![```markdown ! Meta AI Logo (https://example.com/meta-ai-logo) **Description:** The image displays a logo with a stylized infinity loop followed by the text "Meta AI". The infinity loop is placed to the left of the text. Both the symbol and text are white, set against a dark background. The infinity loop suggests continuity and innovation, aligning with the theme of artificial intelligence. The text "Meta AI" is written in a modern, sans-serif font. **Visual Elements:** - **Infinity Loop:** Positioned on the left, symbolizing concepts like infinity, connection, or innovation. - **Text "Meta AI":** Located to the right of the loop. **Color Scheme:** White elements on a dark background. **Typography:** Modern sans-serif font, suggesting a contemporary and forward-thinking brand identity. ``` Logo Description automatically generated](Picture3.jpg)
Types of Convexity

### Notes:
Further, strongly convex means we can subtract off a multiple of x^2 and the function remains convex.  This means the function’s growth is such that it is bounded below by a convex function.

In general, strongly => strictly => convex, and the reverse are false in general.

<!-- Slide number: 30 -->

![```markdown ### Description of the Image The image is a graph of a parabola. The visual elements include: - **Axes:** - **X-axis:** Horizontal axis, with an arrow pointing to the right. - **Y-axis:** Vertical axis, with an arrow pointing upwards. - **Parabola:** - The curve is a symmetrical parabola opening upwards. - It is centered on the Y-axis, indicating it is likely of the form \(y = ax^2\). ### Relationships and Characteristics - The vertex of the parabola is on the origin (0, 0), as the graph seems to be symmetric with respect to the Y-axis. - The curve represents the quadratic graph \(y = x^2\), where the increase in the x-value results in a higher y-value symmetrically on both sides of the Y-axis. ``` Diagram Description automatically generated with medium confidence](Picture16.jpg)

![```markdown ! A chart showing a blue parabolic curve on a coordinate plane. (chart-description.png) - **Visual Elements**: - **Axes**: Black horizontal (x-axis) and vertical (y-axis) lines. - **Curve**: Blue parabolic curve. - **Description**: - The curve is symmetrical and oriented upwards. - The vertex of the parabola is at the origin where the x-axis and y-axis intersect. - The curve widens as it moves away from the vertex in both directions along the x-axis. ```](Picture9.jpg)

![The image is a graph depicting an exponential growth curve. ### Elements and Description: - **Axes**: - The horizontal axis (x-axis) is a black line with an arrow pointing to the right, indicating the positive direction. - The vertical axis (y-axis) is a black line with an arrow pointing upwards, indicating the positive direction. - **Curve**: - The curve is a blue line that starts near the origin and rises steeply as it moves to the right, illustrating exponential growth. ### Relationships: - The curve begins close to the origin point of the axes, indicating a small initial value. - It gradually increases at an accelerating rate, characteristic of exponential growth, which is shown by its steep upward trajectory. - No numerical values, labels, or tick marks are visible on the axes, so exact points and rates of growth are not specified. Shape Description automatically generated with medium confidence](Picture14.jpg)

![```markdown ! Meta AI Logo (https://path-to-image) **Description**: This image features the "Meta AI" logo. It comprises two main elements: 1. A stylized infinity loop symbol on the left. 2. The text "Meta AI" on the right in a bold, modern font. **Colors**: - The infinity loop and text are in white. **Background**: - The background is black, providing contrast to the white elements of the logo. **Alignment**: - The infinity loop is centered vertically with the text and positioned to the left of the words "Meta AI". The design is simple and modern, with a clean and professional look, emphasizing the brand identity. The white elements stand out against the dark background, enhancing visibility and readability. ``` Logo Description automatically generated](Picture2.jpg)
Types of Convexity

### Notes:
The essential geometry may be more clear if we consider twice-differentiable functions.

Convex means non-negative second derivative -- slope never decreases.
Strictly convex means positive second derivative – slope always increases.
Strongly convex means the second derivative is bounded below – slope always increases, never below a certain rate.

<!-- Slide number: 31 -->

![```markdown ! Chart Description (#) - **Axes:** - The graph has an x-axis (horizontal) and a y-axis (vertical), both represented by black lines with arrowheads indicating positive directions. - **Curve:** - A blue curve is present on the graph, representing a function with a general U-shape. The curve first decreases, reaches a minimum point, and then increases. - **Points:** - Two red points are marked on the curve: - The first red point is on the curve's minimum area to the left. - The second red point is located on the ascending section to the right. - **Dashed Lines:** - A dashed black line connects the two red points directly. - Vertical dashed lines (black) extend from each red point down to the x-axis. - **Interpretation:** - The curved line and points suggest the graph represents a mathematical function, likely a parabola, and the line connecting two points might indicate a secant line, often used to demonstrate the average rate of change between the two points on the curve. ``` Chart, line chart Description automatically generated](Picture1.jpg)

![```markdown ! Meta AI Logo (image.png) ### Description - **Logo**: The image features two main components: - A stylized, continuous loop resembling the infinity symbol. - The text "Meta AI" written in a bold, modern sans-serif font. - **Color**: The logo is white on a transparent or dark background, emphasizing simplicity and clarity. - **Arrangement**: - The infinity symbol is positioned to the left of the text. - "Meta AI" is horizontally aligned with the symbol, suggesting an integrated and cohesive theme. - **Conceptual Interpretation**: - The infinity symbol may represent endless possibilities, innovation, or continuity in AI development. - The text reinforces the brand identity with the focus on AI. ``` Logo Description automatically generated](Picture4.jpg)
Why Study Convexity?

### Notes:
Our main reason for studying convex functions is their connection to local minima.  Functions are convex near local minima.

A function which is strictly convex has a unique local minimum.  This is generally not the case in ML, but it may locally be true in a particular region of the space.

There are relatively few theorems in the generic case, since the geometry (especially in high dimensions) is very complicated.

<!-- Slide number: 32 -->

Convergence of Robbins-Monro, and a Fundamental Speed Limit

![```markdown # Image Description ## Visual: - The image contains a logo and text arranged horizontally. - The logo resembles an infinity symbol styled with rounded edges. ## Text: - Positioned to the right of the logo, the text says "Meta AI" in white letters. ## Color and Background: - The background is black, enhancing the contrast with the white logo and text. ## Elements and Relationships: - The logo and text are aligned horizontally and centered in the image, suggesting cohesion as a brand representation. - The use of white on a black background highlights the elements, ensuring clear visibility and emphasis on the brand name. ``` Logo Description automatically generated](Picture1.jpg)

### Notes:

<!-- Slide number: 33 -->

![```markdown ! Chart Description (chart-description.png) ### Diagram Overview - **Axes**: - X-axis: Horizontal with an arrow pointing to the right. - Y-axis: Vertical with an arrow pointing upwards. Both axes intersect at the origin. - **Lines**: - A bold blue line with three segments. The line first decreases, then increases steadily, and finally increases sharply. - A dashed gray line representing a slope that starts low and rises steadily. - **Points**: - Two red dots located at different points on the blue line: - The first is on the lower left segment, with a vertical dashed line extending down to the X-axis. - The second is on the upper right segment, with a vertical dashed line also extending down to the X-axis. ### Relationships and Visual Elements - The blue line may represent a function, with changes in direction indicating turning points. - The dashed gray line suggests a trend or average slope between the two red points. - Vertical dashed lines from the red points to the X-axis may indicate specific values or intervals on the X-axis. - There is no text or labels defining specific values or measurements on the axes or lines. ``` Chart, line chart Description automatically generated](Picture2.jpg)

![The image depicts a two-dimensional Cartesian coordinate system featuring a parabolic curve. Here is a detailed description: - **Axes:** - The horizontal axis is the x-axis, with an arrow pointing to the right, indicating increasing positive values. - The vertical axis is the y-axis, with an arrow pointing upwards, indicating increasing positive values. - **Curve:** - The blue curve represents a parabola opening upwards, indicative of a quadratic function with a positive leading coefficient. - The vertex of the parabola is at the origin (0, 0), where the curve reaches its minimum point. - **Relationships:** - The parabola is symmetric about the y-axis. There are no visible labels, legends, or numerical values provided on the axes. The graph illustrates the general shape and orientation of a standard quadratic function, \( y = ax^2 \), where \( a > 0 \). Diagram Description automatically generated with medium confidence](Picture1.jpg)

![The image depicts the logo of "Meta AI". It consists of the following elements: - **Icon**: On the left side, there is an infinity symbol, stylized to resemble an "M" that may suggest a connection to the name "Meta". - **Text**: To the right of the icon, the text "Meta AI" is written in a modern, sans-serif font. The logo is presented in white against a transparent background, suggesting versatility for use on various backgrounds. The elements are centrally aligned, and the overall appearance is sleek and minimalist. Logo Description automatically generated](Picture4.jpg)
Robbins-Monro Convergence Rate?

### Notes:
So finally, what can we say about convergence and Robbins-Monro?

For general convex functions, error asymptotically looks like O(1 / sqrt(n)),
And with more assumptions, we can get asymptotic error O(1/n)

So…. Wow.  All that work to observe that we’ve got sublinear convergence.  And yet SGD and its variants remain the workhorse methods in training deep networks.

<!-- Slide number: 34 -->
We know there are very fast algorithms.

For example, Newton’s method also finds zeros, but converges quadratically.
Is SGD used just for practical reasons?  Or is there something deep?

Next: the difference between small-data and big-data optimization.

![```markdown ! Meta AI Logo (https://your-image-url.com) ### Description - **Visual Element:** Logo - **Logo design:** An abstract, linear design resembling the infinity symbol or a stylized "M." - **Text:** "Meta AI" - **Color:** The design is in white on a transparent background. ### Relationships - The abstract symbol is positioned to the left of the text "Meta AI", suggesting a brand logo where the symbol represents the company and the text specifies the division or focus area, which is artificial intelligence (AI). ``` Logo Description automatically generated](Picture2.jpg)
Why Use Robbins-Monro?

### Notes:
OK, so why not use something better?  Newton’s method, for example, converges quadratically.

Is it just for practical reasons like limited memory?  Or is there something more at work?

Next up – what we’re looking at is two very different regimes of optimization.

<!-- Slide number: 35 -->

*Independent, identically-distributed.

![```markdown ! Meta AI Branding (meta_ai_branding.png) This image features a logo consisting of two elements: 1. A stylized infinity loop or "M" icon on the left, rendered in white. 2. The text "Meta AI" placed directly to the right of the icon, also in white. The background is black, creating a high contrast with the white elements of the logo, ensuring they stand out prominently. The layout is simple and clear, with the icon integrated cohesively with the text, suggesting a modern and innovative identity. ``` Logo Description automatically generated](Picture2.jpg)
Stochastic Approximation

### Notes:
Recall that our empirical loss is a random sum, and its variance is asymptotically described by the central limit theorem.

Similarly, a lot is known about estimating parameters in models.  What we need here is the Cramer-Rao lower bound.  We assume our estimator for theta is unbiased (i.e. the expected value of theta converges to the correct value), and hence it can’t avoid the Cramer-Rao lower bound.
The variance of the error in theta is bounded by 1 over the Fisher information.

<!-- Slide number: 36 -->

![```markdown # Description of 3D Surface Plot ## Axes - **X-axis**: Labeled as "Mean" with values ranging from 0.0 to 3.0. - **Y-axis**: Labeled as "Variance" with values ranging from 0.0 to 3.0. - **Z-axis**: Labeled as "Log-likelihood" with values ranging from -3.0 to -1.5. ## Surface - The surface is a 3D plot with contour lines, indicating varying levels of log-likelihood. - Color gradient ranges from purple to yellow, where yellow represents higher values on the z-axis (greater log-likelihood). - The surface shows a peak towards the center-right, indicating the point of maximum log-likelihood. ## Relationships - There is a clear relationship between the 'Mean' and 'Variance' parameters and the 'Log-likelihood'. - As the mean and variance change, the log-likelihood changes, as illustrated by the surface and color gradient. - The contour lines suggest the steepness or flatness of the surface, indicating areas where small changes in mean and variance result in significant changes in log-likelihood. ## Observations - The peak of the surface indicates the point where the parameter values result in the highest log-likelihood. - The surface tends to be more elevated in regions with both moderate mean and variance. ```](Picture1.jpg)

![```markdown ! Meta AI Logo (https://example.com/image.png) The image is a logo consisting of two main elements: 1. On the left, there is a stylized infinity symbol, resembling an "M" which represents the brand identity. 2. To the right, the text "Meta AI" is displayed in a sans-serif font. The color scheme is white, and the logo is set against a black background, creating a high-contrast, modern appearance. ``` Logo Description automatically generated](Picture5.jpg)
Fisher Information

### Notes:
Given a parameter theta, Fisher information is the expectation (over all possible sample points) of the ‘score’ function.
The score is the gradient of the log-likelihood of X with respect to theta.  If theta is correct, the expectation of the score is zero.  Otherwise, it points toward the true theta.

Intuitively, it tells us (in an L^2 average way) how much we learn about theta when observing X: if the score is large where the density is concentrated, and theta is not correct, the average gradient will be large and we’ll get to the true theta quickly.

It’s worth pointing out that the Fisher information depends on the parametrization.

<!-- Slide number: 37 -->

![```markdown ! Meta AI Logo (https://www.example.com/meta-ai-logo) Description: The image displays the "Meta AI" logo. - The logo includes a stylized infinity symbol on the left. - The text "Meta AI" is written in a bold, modern font to the right of the symbol. - Both the symbol and text are white, creating a clean and professional look. - The background is transparent or black to contrast with the white elements. There are no additional elements such as charts, diagrams, or labels besides the logo. ``` Logo Description automatically generated](Picture2.jpg)
Fisher Information

### Notes:
To link this to convergence, we need one fact.  Fisher information is linear for iid observations.

If I have N observations, I have N times the information (just write out the log-likelihood).

So we can rewrite Cramer-Rao in terms of the number of samples; the single-sample information is just some constant,
And in the iid case the variance is O(1/N).

Since no estimator, whether it’s an explicit formula, an iterative method, gradient-based, batch-based, whatever, can beat this bound, we see the sublinear convergence of SGD is asymptotically optimal(!)

<!-- Slide number: 38 -->

![```markdown ! Meta AI Logo (image.png) - **Visual Elements**: - **Logo Symbol**: A stylized, symmetrical "M" shaped like an infinity symbol. - **Text**: The phrase "Meta AI" appears to the right of the symbol in a clean, sans-serif font. - **Color Scheme**: - The entire image, including the logo and text, is white against a black background. - **Relationships**: - The logo symbol is placed to the left of the text "Meta AI". The design is simple and modern, representing the brand identity. - **Overall Design**: - The minimalist and sleek design is likely intended to convey innovation and technological advancement. ``` Logo Description automatically generated](Picture2.jpg)
Wait, what?

### Notes:
This might be jarring.  First, we know second-order methods exist, and they can converge quadratically.  Yet we claim SGD’s sublinear rate is optimal by Cramer-Rao.

Well, (1) is a statement about convergence wrt number of iterations, given a fixed problem.

And (2), (3) describe convergence as we increase the number of samples we use.

These are just different.

<!-- Slide number: 39 -->

![```markdown ! Meta AI Logo (meta_ai_logo.png) Description: - The image is a logo containing a stylized infinity symbol and the text "Meta AI." - The infinity symbol is positioned to the left of the text. - The text "Meta AI" is written in a clean, sans-serif font. - The color of both the symbol and text is white, displayed against a transparent or dark background. ``` Logo Description automatically generated](Picture2.jpg)
Thought Experiment

### Notes:
What would happen if we run Newton’s method on our full data set?

This is fine.  The loss converges quadratically… to L_N.  There’s no convergence to L_\infty, so no conflict with Cramer-Rao.

But if we add more data?
First, eventually this is impractical.  The constants kill us: large matrix inversions, memory constraints, etc.
We’re forced back into incremental updates, where we’ll see Cramer-Rao.

<!-- Slide number: 40 -->

![```markdown ! Meta AI Logo (https://example.com/meta-ai-logo.png) Description: - The image is a logo consisting of two main elements. - On the left, there is a stylized infinity symbol, which is interconnected, resembling the letter "M". - On the right, the text "Meta AI" is displayed. - The text is in a clean, sans-serif font. - Both the symbol and text are white on a transparent background, creating a sleek and modern appearance. Visual Relationships: - The infinity symbol represents continuity and innovation. - The text "Meta AI" complements the symbol, indicating the association with artificial intelligence under the "Meta" brand. There are no additional charts, diagrams, or numerical elements present. ``` Logo Description automatically generated](Picture2.jpg)
Concretely: Batch Methods and New Data

### Notes:
In fact, on paper at least, we can add data to a batch method.

Let theta-star_n be the minimizer of L_N (i.e. the batch optimum).  Let’s add another point and see how it changes.
This next formula is just expanding the loss in Taylor series around theta-star-n-minus-1 and using the fact that the gradient is zero for the first n-1 terms at the minimum.

But it looks formally like an SGD step, and it turns out the rate of convergence is provably identical.  You can’t beat the CLT.

<!-- Slide number: 41 -->

![```markdown ! Meta AI Logo (https://example.com/meta_ai_logo.png) - **Background Color:** Black - **Logo Elements:** - **Symbol:** An infinity symbol in white color, resembling an "M" shape. - **Text:** "Meta AI" in white color. - **Placement:** - The symbol is to the left of the text. - The text "Meta AI" is written in a clean, modern sans-serif font. - **Alignment:** Centered horizontally. ``` Logo Description automatically generated](Picture2.jpg)
Recap So Far

### Notes:
So to summarize the convergence story:

We’re given random observations, but we want to minimize an expectation (which we don’t have access to, only samples).

This fundamentally limits the convergence rate.  You can’t do any better than the Cramer-Rao bound.

Which makes optimization in ML quite different from the classical setting, where test and train are the same thing.  In ML, they’re different observations of the same random variable, and we should be concerned with the convergence rate to the expected loss L_infty, not empirical L_N.

<!-- Slide number: 42 -->

Summary: Robbins-Monro and Big Data

![```markdown ! Meta AI Logo (https://example.com/meta-ai-logo.png) ### Description - **Logo:** The image features the logo of "Meta AI." - **Design:** - A stylized infinity symbol is placed to the left, representing boundlessness or ongoing innovation. - The text "Meta AI" is displayed in a clean, modern sans-serif font. - **Color Scheme:** Both the symbol and text are in white against a transparent or potentially dark background. ### Interpretation - The logo conveys a sense of modernity and forward-thinking, aligning with Meta AI's focus on cutting-edge technology and artificial intelligence development. ``` Logo Description automatically generated](Picture1.jpg)

### Notes:

<!-- Slide number: 43 -->

![```markdown ! Meta AI Logo (https://assets.website-files.com/5a5073b946c9640001e183b2/634aee214cdc5a76d9ec8a7e_meta_ai_horizontal_white.png) ### Description The image is a logo consisting of two main elements: 1. **Icon**: An abstract, stylized infinity symbol, resembling a horizontal "M". This is positioned to the left side of the text. 2. **Text**: The words "Meta AI" are written in a clean, sans-serif font. The text is aligned horizontally, with "Meta" followed by "AI". ### Color - The logo is entirely white. ### Background - The background is black, creating a strong contrast with the white logo. ### Style - The design is minimalistic and modern, using simple geometric shapes and a straightforward font to convey a sense of technological sophistication. No additional text or labels are present in the image. ``` Logo Description automatically generated](Picture2.jpg)
Stochastic Approximation and Big Data

### Notes:
All this may not have made much practical difference when data was small.  But recently, data in many settings is close to infinite.

In many real-world applications, models are trained in an online fashion: they use each data point only once.

In this regime, the amount of data you visit is the key thing in the fundamental error estimates.  To get close to L_infty you don’t want to focus so much on convergence to particular observations, but on asymptotic convergence to the true distribution.

<!-- Slide number: 44 -->

![The image displays a logo with two primary elements: 1. **Symbol**: On the left side, there is a stylized infinity loop icon, resembling the shape of a twisted loop or abstract letter "M". The icon is white and bold against a dark background. 2. **Text**: To the right of the symbol, the text "Meta AI" is displayed. The font is sans-serif, white, and bold, matching the visual style of the symbol. The overall presentation combines a modern, minimalistic design with the use of white elements on a dark background, suggesting a clean and futuristic aesthetic. Logo Description automatically generated](Picture2.jpg)
Stochastic Approximation without Big Data?

### Notes:
Even without big data, we can apply this thinking.

For example, it’s common to apply some kind of regularization in small-data scenarios, to prevent overfitting.

However, data augmentation is also a very effective regularizer.  And in this stochastic-approximation sense, governed by the CLT, it’s arguably the ideal regularizer (if your compute budget allows, and you have effective augmentations).

<!-- Slide number: 45 -->

![```markdown ! Meta AI Logo (ImageURL) **Description:** The image features the logo for "Meta AI." The design includes a stylized infinity symbol followed by the text "Meta AI" in large, white font. The infinity symbol is positioned to the left of the text and is composed of two connected loops, resembling the number eight on its side. The background is black, creating a strong contrast with the white logo elements, enhancing visibility and emphasis. **Visual Elements:** - **Infinity Symbol:** Represents innovation and endless possibilities. - **Text ("Meta AI"):** Indicates the brand identity or division related to artificial intelligence. - **Color Scheme:** White on black, providing high contrast and clarity. **Relationships:** The infinity symbol and the text "Meta AI" are visually aligned, suggesting a cohesive brand identity. The logo's simplicity and contrast with the background make it easy to recognize and memorable. ``` Logo Description automatically generated](Picture2.jpg)
Summary: Stochastic Gradient Methods

### Notes: