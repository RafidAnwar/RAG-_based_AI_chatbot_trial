---
layout: default
permalink: /projects/
title: "Projects"
---
<div class="proj-list">

<div class="proj">
<div class="proj-top">
<span class="proj-badge">MLOps · Web App</span>
</div>
<h3 class="proj-title">MLOps-Enabled Canine Health Prediction Web App — Dog Aging Project</h3>
<div class="proj-links">
<a class="job-link" href="https://github.com/RafidAnwar/dog_aging_project_MLOps_deployment"><i class="fa-brands fa-github"></i> GitHub</a>
<a class="job-link" href="https://dap-analytic-avengers.azurewebsites.net"><i class="fa-solid fa-arrow-up-right-from-square"></i> Live app</a>
</div>
<div class="chips">
<span class="chip">Python</span>
<span class="chip">SQL</span>
<span class="chip">MLflow</span>
<span class="chip">Docker</span>
<span class="chip">Azure App Service</span>
<span class="chip">GitHub Actions</span>
<span class="chip">CI/CD</span>
</div>
<ul>
<li>Processed <span class="metric">40k+</span> longitudinal records with SQL and Python: statistical analysis, feature engineering and predictive regression models.</li>
<li>Built reproducible workflows with MLflow, automated tests and Docker, deployed to Azure App Service via GitHub Actions CI/CD.</li>
</ul>

<details class="proj-details">
<summary>More details</summary>
<p> <b>Objectives:</b> <br>Dog owners often struggle to detect early signs of cognitive dysfunction in aging pets or understand how specific factors contribute to common diseases, lacking simple tools for proactive care.
This project addresses these challenges through two core achievements: (1)delivering personalized cognitive dysfunction predictions via interactive questionnaires that track health changes over time (including 6-month follow-ups), and (2) providing tailored regression-based recommendations of the user’s dog breed to mitigate nine key physical diseases by analyzing user-selected variables. Leveraging over 40,000 samples from Dog Aging Project.org, it transforms research data into an accessible app that empowers owners with actionable insights for better canine health outcomes.
<br>
<b>Implementation:</b>
  <br>
<b>Data Preparation</b>
  <ul><li>Used SQL to combine and clean Dog Aging Project datasets by filtering data based on requirements and joining multiple tables to create a database of dogs’ health, behavior, and lifestyle.</li>
  <li>Loaded and explored the database using Pandas, performing exploratory data analysis (EDA), including descriptive statistics and visualization of key variables related to canine aging and health.</li></ul><br>
<b>Feature Selection and Analysis</b>
  <ul><li>Applied Pearson's R and Spearman's Rho correlation analyses to identify impactful variables associated with nine physical diseases and cognitive dysfunction.</li>
  <li>Performed feature importance ranking using logistic regression and decision tree regressors from scikit-learn, selecting optimal predictors for modeling.</li></ul><br>
<b>Model Development</b>
  <ul><li>Built two predictive regression models with StatsModels and scikit-learn: one for forecasting cognitive dysfunction risk (using owner questionnaire based on CSLB inputs) and another for generating disease prevention recommendations based on selected variables.</li>
  <li>Evaluated models with cross-validation, metrics (e.g., R², MSE), and interpretability checks to validate performance and generalizability.</li></ul><br>
<b>Application Deployment</b>
 <ul> <li>Built and deployed a cross-platform Streamlit application for dog health analytics, with interactive questionnaires, follow-up assessments, breed-specific disease cautions, cognitive dysfunction predictions and disease prevention recommendations.</li>
  <li>Used Docker for reproducible deployment of the complete pipeline across Windows, macOS, and Linux, including dependency management, runtime configuration, and error handling for reliable distribution and execution.</li></ul><br>
<b>MLOps implementation </b>
 <ul> <li>Integrated MLflow to track machine learning experiments, compare Linear Regression, Ridge 
Regression, and Random Forest models, log hyperparameters and evaluation metrics (MAE, 
RMSE, R²), and manage serialized model artifacts for reproducible training. </li>
  <li>Dockerized the Streamlit application by creating a Dockerfile and configuring the application 
environment, enabling consistent execution across local and cloud environments. </li>
  <li>Implemented GitHub Actions workflows triggered by pushes and pull requests to the main 
branch, automating code-quality checks using Ruff, unit testing with Pytest, and Docker image 
build validation. </li>
  <li>Automated Docker image builds and publishing to Docker Hub, followed by Azure App Service 
restarts to pull and deploy updated application images whenever changes are pushed or merged 
into the main branch. </li>
  <li>Deployed the containerized Streamlit application to Microsoft Azure App Service, integrating the 
trained ML model to provide interactive canine cognitive dysfunction predictions. Webapp url > 
https://dap-analytic-avengers.azurewebsites.net </li></ul>
</p>
</details>

<div class="proj-media">
<figure><img src="/msc/dog1.png" alt="Screenshot"><figcaption>User interface.</figcaption></figure>
<figure><img src="/msc/dog2.png" alt="Screenshot"><figcaption> CSLB Analysis.</figcaption></figure>
<figure><img src="/msc/dog3.png" alt="Screenshot"><figcaption>Regression analysis.</figcaption></figure>
</div>


<!-- VIDEO (YouTube): remove the markers and replace VIDEO_ID with the part after v= in the YouTube link
<div class="video-wrap">
<iframe src="https://www.youtube.com/embed/VIDEO_ID" title="Project demo" allowfullscreen></iframe>
</div>
-->

<!-- VIDEO (uploaded file): upload demo.mp4 (max 25 MB on the GitHub website), then remove the markers
<video class="proj-video" controls preload="metadata"><source src="/demo.mp4" type="video/mp4"></video>
-->
</div>

<div class="proj">
<div class="proj-top">
<span class="proj-badge">Analog IC Design</span>
</div>
<h3 class="proj-title">Operational Amplifier &amp; Bandgap Voltage Reference — Cadence Virtuoso</h3>
<div class="chips">
<span class="chip">Cadence Virtuoso</span>
<span class="chip">MOSFET design</span>
<span class="chip">Monte Carlo</span>
<span class="chip">Layout</span>
</div>
<ul>
<li>Designed a MOSFET-based op-amp and bandgap reference that met all specifications at nominal conditions.</li>
<li>Ran corner and Monte Carlo simulations for robustness under process variation.</li>
<li>Completed layout and post-layout simulation.</li>
</ul>

<!-- DETAILS: remove the comment markers and write more about the project
<details class="proj-details">
<summary>More details</summary>
<p>PASTE A LONGER DESCRIPTION HERE.</p>
</details>
-->

<div class="proj-media">
<figure><img src="/msc/cadence1.png" alt="Schematic"><figcaption>OPAMP schematic diagram.</figcaption></figure>
<figure><img src="/msc/cadence2.png" alt="graph"><figcaption>Input/Output Voltage Swing.</figcaption></figure>
<figure><img src="/msc/cadence3.png" alt="layout"><figcaption>OPAMP layout design.</figcaption></figure>
<figure><img src="/msc/cadence4.png" alt="bgr"><figcaption>BGR Layout.</figcaption></figure>
</div>

<!-- VIDEO (YouTube): remove the markers and replace VIDEO_ID
<div class="video-wrap">
<iframe src="https://www.youtube.com/embed/VIDEO_ID" title="Project demo" allowfullscreen></iframe>
</div>
-->
</div>

<div class="proj">
<div class="proj-top">
<span class="proj-badge">Digital Logic</span> </div>
<h3 class="proj-title">Designing and Hardware Implementation of a Basic Calculator Using Digital Logic Circuits on A PCB </h3>
<div class="chips"><span class="chip">Proteus Design Suite</span><span class="chip">PCB design</span></div>
<p>Arithmetic operations built from digital logic circuits in Proteus and implemented on a PCB.</p>
<details class="proj-details">
<summary>More details</summary>
<p>
<b>Objectives:</b> <br>
The project was about designing calculator with logic circuits which would take two single digit decimal inputs and according to the operator’s choicewould add, subtract, multiply or divide the numbers and show the required output. Here we tried to design a circuit which took two inputs and performed all the four operations beforehand and gave the desired output according to the operator’s choice. <br>
<b>Implementation:</b> <br>
The inputs were taken according to the operator and the result was shown in accordance with the operator’s choice by passing the results of each operation through an array of 4 to 1 MUX and then on to the 7 segment display. There were mainly 3 steps of designing:- 1. Simulation using Proteus,2. PCB Designing, 3. Hardware Implementation.
</p>
</details>
<div class="proj-media">
  <figure>
    <img src="/msc/calc1.png" alt="Multiplier schematic">
    <figcaption>Working Schematic of Multiplier</figcaption>
  </figure>

  <figure>
    <img src="/msc/calc2.png" alt="Adder/Subtractor PCB">
    <figcaption>PCB of Adder/Subtractor</figcaption>
  </figure>
</div>
</div>

<div class="proj">
<div class="proj-top">
<span class="proj-badge">Signal Processing</span></div>
<h3 class="proj-title">ANALYSIS OF TOUCHTONE DIALING WITH DTMF SIGNALING VIA MATLAB FOR AUDIO SIGNAL PROCESSING </h3>
<div class="chips"><span class="chip">MATLAB</span><span class="chip">Audio signals</span></div>
<p>Analysis of touch-tone dialing with DTMF signaling using audio signal processing in MATLAB.</p>
<details class="proj-details">
<summary>More details</summary>
<p>
<b>Objectives:</b> <br>
This project consisted of two main parts: Part A involved creating a touchtone keypad to generate corresponding DTMF tones and save an 11-digit number as an audio file. Part B centered on decoding a given audio file to determine an 8-digit number and display it in a GUI window. It demonstrated real-world applications of signal processing and user interface design by using MATLAB's functions and GUI features for touchtone signal analysis.<br>
<b>Implementation:</b>
<ul><li>Using Matlabs GUI design tools made the basic interface of the DTMF keypad and then wrote the basic codes to show the button pressed on my gui text bar and generating the specific key sounds.</li>
<li>For the second part another GUI Window was designed where the user would upload the audio file which will be analyzed using the “audioread” function and according to the specific frequency of DTMF keys the result will be decoded.</li>
</ul>
</p>
</details>
<div class="proj-media"><figure><img src="/msc/dtmf.png" alt="DTMF"><figcaption>Designed Keypad and key tone decoder in Matlab GUI</figcaption></figure></div>
</div>

<div class="proj">
<div class="proj-top">
<span class="proj-badge">Signal Processing</span></div>
<h3 class="proj-title">PERSON RECOGNITION BY VOICE DETECTION USING MATLAB</h3>
<div class="chips"><span class="chip">MATLAB</span><span class="chip">Voice detection</span></div>
<p>Person recognition using voice detection, implemented in MATLAB.</p>

<details class="proj-details">
<summary>More details</summary>
<p>
<b>Objectives:</b> <br>
This project's objective is to create a voice recognition system that can recognize people by their speech using MATLAB. When a user says a particular word or phrase (like "IUT"), the system will analyze their distinct vocal features to differentiate between registered users. If it recognizes the speaker, the system will give back their identification; if not, it will say, "You are an unknown person to me."<br>
<b>Implementation:</b>
<ul><li>Initially, I developed a voice recording system in MATLAB using built-in functions to record the voices of team members and create a dataset.</li>
<li>Next, a user-defined function was implemented for speech recognition, utilizing the cross-correlation technique to compare voice samples. The test voice was recorded and matched against the stored dataset, with the result determined by identifying the maximum correlation value.</li>
<li>Finally, a Graphical User Interface (GUI) was designed that allows new users to record test files and run the speech recognition function which would generate the result and tell if the user is one of the registered users or not.</li>
</ul>
</p>
</details>
<div class="proj-media"><figure><img src="/msc/voice.png" alt="voice"><figcaption>Designed GUI for voice recording and detection in MATLAB</figcaption></figure></div>
</div>

<div class="proj">
<div class="proj-top">
<span class="proj-badge">Signal Processing</span></div>
<h3 class="proj-title">Digital Filter Design</h3>
<div class="chips"><span class="chip">MATLAB</span><span class="chip">Simulink</span></div>
<p>Design and analysis of digital filters with a comparative assessment of Butterworth and Chebyshev filters.</p>
<!-- PICTURES / VIDEO: remove the markers and add media here
<div class="proj-media"><figure><img src="/filter1.png" alt="Filters"></figure></div>
-->
</div>
</div>
