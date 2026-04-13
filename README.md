# Synthetic Patient Dataset for Healthcare Data Management Research

## Overview

This repository provides a **synthetic patient dataset** generated for research purposes in the domain of secure healthcare data management, blockchain-based systems, and data analytics.

The dataset has been created using the Python library Faker to simulate realistic yet **non-identifiable patient records**, ensuring full compliance with ethical standards and privacy regulations.

## 🎯 Purpose

This dataset supports the research work titled:

**“A Secure and Efficient Blockchain-Based Framework for Healthcare Data Management Using Decentralized Storage and Advanced Cryptographic Techniques.”**

It is intended for:

* Academic research and experimentation
* Machine Learning and Data Analytics
* Blockchain-based healthcare applications
* Testing and validation of healthcare systems

## 📊 Dataset Description

The dataset contains 1000 synthetic patient records, with the following attributes:

| Feature Name          | Description                             |
| --------------------- | --------------------------------------- |
| Patient_ID            | Unique identifier for each patient      |
| Name                  | Randomly generated full name            |
| Date_of_Birth         | Patient’s date of birth                 |
| Gender                | Male / Female / Other                   |
| Medical_Conditions    | One or more simulated health conditions |
| Medications           | Assigned medication(s)                  |
| Allergies             | Known allergy information               |
| Last_Appointment_Date | Most recent visit date                  |


## Data Generation Methodology

* Data is generated programmatically using the Faker library in Python.
* Randomization techniques are applied to ensure variability and realism.
* Medical attributes (conditions, medications, allergies) are selected from predefined clinically inspired lists.
* No real patient data is used.

## How to Reproduce the Dataset

1. Install dependencies:
```bash
pip install faker pandas
```
2. Run the script:
```bash
python generate_data.py
```
3. Output:
```bash
patient_dataset.csv
```
# Ethical Considerations

* This dataset is fully synthetic.
* It does not contain any real or identifiable patient information.
* Suitable for open research, teaching, and experimentation without privacy concerns.

##  Access the Dataset

The dataset is publicly available in this repository:
https://github.com/mksinghgithub/Synthetic-patient-dataset.git
---

