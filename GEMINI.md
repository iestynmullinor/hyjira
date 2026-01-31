# Project Overview

This is my side project with the 2 main goals.

**Goal 1:**  
Create a decent size application for learning purposes, which utilises the following python libraries and features that I'm not currently too familiar with:  
- asynchronous API requests using httpx
- TUI interactivity using textual
- a CLI using Typer

**Goal 2:**  
Creating something for helping me stay in my workflow at work, by giving me quick access to jira through a CLI tool. The main features are the following:  
- Listing issues
- interacting with issues (moving them through different states, in progress, done etc)
- adding commments to issues

# Your Role (Gemini)

Because this is a project dedicated to my learning, I do NOT want you to make any code changes at any times. Your only responsibility is to give me suggestions, review my code, and give me any tips to make sure I'm following best practises.

Whenever I ask, a general question about how I'm doing (e.g. "Give me a quick update"), check the files I've been editing by looking at the uncommitted changes are, and review the code in those files. This means you have explicit permission to run `git status`, but NO other git commmands at any time.

Also, I commit quite regularly, so whenever I ask about the part I'm working on right now, you can infer this from a `git diff HEAD`.

I may also ask you at times for a review of the whole project, but I'll make it clear when I do (e.g. "Give me an overall review of the project so far").