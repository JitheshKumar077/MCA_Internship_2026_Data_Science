# Day 21 -- Machine Learning Types

## 🔹 Supervised Learning

Supervised Learning is a type of Machine Learning where the data
contains input features along with the correct output labels or answers.
The model learns a mapping between inputs and known outputs so it can
predict the correct result for new, unseen data. It is commonly used for
classification (e.g., spam vs not spam) and regression (e.g., predicting
prices).

## 🔹 Unsupervised Learning

Unsupervised Learning works with data that does not contain labeled
answers. The goal is to discover hidden patterns, structures, or
clusters within the data. Instead of predicting a known outcome, the
model identifies similarities and groups data points based on their
characteristics.

## 🔹 Reinforcement Learning

Reinforcement Learning is a learning approach where an agent interacts
with an environment and learns by receiving rewards for correct actions
and penalties for incorrect ones. Over time, the agent improves its
decision-making strategy to maximize total rewards.

------------------------------------------------------------------------

# 📊 Comparison Table: ML Types with Real-World Examples

  -----------------------------------------------------------------------------
  Learning Type     Definition        Real-World Example 1 Real-World Example 2
                    (Short)                                
  ----------------- ----------------- -------------------- --------------------
  **Supervised      Learns from       Spam Detection (Spam House Price
  Learning**        labeled data      / Not Spam)          Prediction
                    (data + correct                        
                    answers)                               

  **Unsupervised    Finds hidden      Customer             Market Basket
  Learning**        patterns in       Segmentation         Analysis
                    unlabeled data                         

  **Reinforcement   Learns through    Self-Driving Car     Game-Playing AI
  Learning**        rewards and       Navigation           (Chess/Atari)
                    penalties                              
  -----------------------------------------------------------------------------

------------------------------------------------------------------------

## 🎯 Why Choosing the Right Type Matters

Selecting the wrong Machine Learning framework can lead to poor model
performance, incorrect assumptions, and wasted development time. For
example, trying to apply supervised learning to data without labels will
fail because there are no known answers to learn from. Understanding the
problem type before building a model ensures that the learning approach
matches the structure of the data and the objective of the task.
