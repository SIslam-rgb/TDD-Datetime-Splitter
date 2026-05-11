# FREENOW App Activity & Multi‑Apping Analysis

## FREENOW Lead Claimant Multi‑Apping Study

### Objective

FREENOW has provided app‑level data for **seven Lead Claimants** (drivers using the platform), covering:

- **Availability data** – when drivers are logged onto and available on the FREENOW app  
- **Trip data** – when drivers are logged on and actively completing FREENOW jobs  
- **Invoice data** – supporting records of completed work  

The purpose of this project is to understand **driver behaviour**, with a particular focus on **multi‑apping** (using multiple ride‑hailing or delivery apps simultaneously).

### Analytical Focus

The primary question is:

> **How much *true* time is spent online on FREENOW, and FREENOW only?**

Drivers may also be working on other platforms such as **Uber, Bolt, Deliveroo**, etc. The team has therefore requested a **daily breakdown** of activity to determine, for example:

- Average daily hours spent **solely on FREENOW**
- Time spent logged into FREENOW while **simultaneously working on other apps**
- The extent to which apparent online time is inflated due to overlaps

### Key Challenges

Several complexities arise when attempting to measure “true” FREENOW time, including:

- **Multi Day Spillover** on Freenow Daily Available hours
- **Overlapping intervals** across apps  
- **Deduplication of time** where sessions overlap, even briefly (e.g. logging off FREENOW while accepting a job on another app)  
- Distinguishing between:
  - Time genuinely attributable to FREENOW activity, and  
  - Time where FREENOW is open but the claimant is actively working on another platform  

To address this, the analysis aims to:

- Exclude overlapping intervals to calculate **accurate FREENOW‑only time**
- Identify and quantify **overlapping durations per day**
- Produce a **clean daily view** of claimant activity that reflects realistic working patterns

This repository contains the data processing logic and analytical steps used to achieve those outputs.
