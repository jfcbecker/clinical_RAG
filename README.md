# SeqOne ML engineer challenge


## Intro

Welcome to the SeqOne Machine Learning engineering challenge. Thank you for taking some of your time for this test. This test asks you to implement a little project around agentic AI, LLM and the kind of questions we are currently dealing with. It is meant to let you have a first approach on current themes we are working on. The goal is also to have a starting point for a conversation in a second interview where we'll review, and discuss the options.

## Subject

The use of LLM and agents is relevant in the context of medical analysis where we deal with raw clinical notes. LLM are a powerful tool to capture information from text, and to generate insights from it. However it is important to complete them with external information, to make sure the generated response are reliable.
In this project, we aim at implementing an AI agent that takes as input a clinical description of a patient disease as those provided in the data folder. The system has to generate a formatted response that gives the genes that are the most likely to cause the disease. 
**Example**
 Description : "Le patient a un syndrome interstitiel pulmonaire. Il est diabétique. Il a également un Glaucome/DMLA"
 Réponse : "The genes that are the most likely to cause the disease are:
 1. Gene1
 2. Gene2
 3. ..."

 The goal is not to use only the knowledge from the LLM but to enrich it with external sources to make the answers reliable. Here the most relevant source to enrich it is the hpo.jax resource. You can find it here : https://hpo.jax.org/. 
 With this database, all human symptoms are encoded with a unique ID of the shape HP:XXXXXXX. The resource also provided a list of all genes associated to a given symptom. The resources files are available here https://hpo.jax.org/data/annotations. You are also free to integrate in your system any resource you find useful.

## Data

In the data folder, you will find a set of generated data meant to represent patient Medical notes that are the purpose of the analysis. These notes are written by the praticians and contain information about the patient's medical history and the symptoms. They are an input point for the patient analysis, and they contain key insights about the patient's condition and can lead to the potential diagnostic gene. 

## Expected work 

The work expected is in 2 steps: 
* Step 1: Implement in python the agent that will take as input a patient description and generate a response with the potential diagnostic gene. The goal of this first step is to discuss how you implement a python project from the beginning. It is **important to have a clean code**, and try to follow best practices such as testing, logging... 
* Step 2: Write a Markdown note in the project to propose a plan to improve the system and further validate it. Please give details about the methods and framework you would use to do this. Also mention the anticipated pitfalls you see. In this second part, the goal is to discuss about LLM and agentic AI good practices, don't be shy and expand on what you think would be the ideal target architecture for the project.

No need to implement the entire solution as it would be too long. A simple Command line interface as in the template, with a first viable system will be fine. Then feel free to give ideas on how to improve it in step 2. 

The overall goal of this exercice is not to pick the best LLM that will give relevant answers by itself, but rather to propose a solution that is tailored to the specific question we want to address.

## Requirements

A template is provided with python3.11 and poetry. If you don't want to use poetry, you can remove it. If you choose to keep poetry : 
* To install the project run `poetry install`. 
* To run the project run `poetry run ask --description "Le patient a un syndrome interstitiel ..."`.

## Advises

* You are free to try what you want. However we suggest you try to implement/detail a solution that corresponds to current best practices in terms of agentic AI. (prompts, data sources, LLMs, etc.)
* No need to use the most advanced LLMs. You can simply use the free models avaiable (don't pay anything for this test!)
* Regarding the frameworks, you can use any framework you want provided they are compatible with a python implementation. If you are not inspired, one way to go is to use HuggingFace's transformers, and run local small models like mistralai/Mistral-7B-Instruct-v0.3. Once again the results themselves are not what matters, rather the ideas, implementation, and evaluation of the solution.
* Have fun ! 