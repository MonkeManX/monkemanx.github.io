---
title: 'Incorporating Causal Prior Knowledge into Deep Neural Networks'
date: 2026-12-16 14:00:00
tags: ["paper-summary", "Causality", "Deep Learning"]
---

**Paper Title:** Incorporating Causal Prior Knowledge into Deep Neural Networks

**Link to Paper:** https://publikationen.bibliothek.kit.edu/1000190209

**Date:** 2023 

**Paper Type:** Causality, Prior Knowledge, Deep Learning

**Short Abstract:**  
The paper, surveys how to incorporate causal prior knowledge into DNNs. The motivation: DNNs need large amounts of data, lack transparency, and learn correlations rather than causes. Causal prior knowledge can reduce data dependency and improve robustness, generalizability, and interpretability. The report reviews the fundamentals of causality and the methods for incorporating prior knowledge.

## 1. Introduction

DNNs need large amounts of training data, and their black-box nature makes it hard to explain their decisions. They find features and their co-occurrence, but they are weak at discovering hidden causalities between features.

The report proposes a framework where the usual training data is combined with an independent source of prior knowledge, given by a causal graph model.

{{< rawhtml >}}

<figure>
    <img style="display: block; margin-left: auto; margin-right: auto; width:90%" src="/attachments/causal_neural_network.png">
</figure>

{{< /rawhtml >}}

## 2. Causality

Two variables can be correlated, but seeing one only lets you predict the other. If there is no causal link, setting the value of one variable won't change the distribution of the other. Causal inference tries to estimate such cause-and-effect relationships from observational data.

The report introduces three frameworks:
* **Structural Causal Models (SCM)**: causal relationships are modeled as structural equations over a Directed Acyclic Graph (DAG). Each variable is a function of its parents in the graph plus an unobserved noise term.
* **Average Treatment Effect (ATE)**: in the potential outcomes framework, each unit has two outcomes, with and without treatment, but we never observe both (the "fundamental problem of causal inference"). The ATE is the expected outcome under the intervention do(T=1) minus the expectation under do(T=0), using the do-operator.
* **Propensity Score Matching (PSM)**: the propensity score is the probability of receiving the treatment given the covariates, usually estimated with logistic regression. Treated units are matched with control units that have similar propensity scores, and the treatment effect is estimated by comparing their outcomes.

## 3. Prior Knowledge Incorporation

Prior knowledge can enter a DNN in three places: the input data, the loss function, and the architecture.

* **Input data**: feature engineering, e.g. attributes derived from physics-based models added to the training data, is the most common way. Graph-based domain knowledge can be fed directly into Graph Neural Networks.
* **Loss function**: penalty terms enforce constraints derived from domain knowledge. Syntactic constraints control model complexity through regularization; semantic constraints encode domain-specific truths, e.g. that predictions must fall into a certain range. The generic hybrid loss is the label-based loss plus a regularization term plus a domain loss weighted by a hyper-parameter.
* **Network architecture**: priors over the network weights, e.g. through transfer learning when target data is scarce, or data augmentation with transformed examples that reflect domain knowledge. Architectural choices like CNNs, RNNs, and GNNs also determine how knowledge representations are integrated.

## 4. Causal Representation Learning

Deng et al. use causal inference for societal event forecasting. Individual Treatment Effects (ITE) estimate the influence of events on societal outcomes in spatiotemporal environments. Constraints derived from the causal model bound the range of the ITE and are enforced through a ReLU-based constraint loss added to the predictor's loss. The ITE also reweights the event frequency features through gating variables before prediction.

Further work surveyed in the report:
* Teshima: model-independent data augmentation that leverages conditional independencies encoded in causal graphs.
* Richens et al.: counterfactual diagnosis, using SCMs over diseases, symptoms, and risk factors to reduce diagnostic errors.
* Kyono et al.: causal graphs as prior knowledge for model selection, scoring how compatible a model's predictions are with the SCM.
* Terziyan and Vitko: a causality-aware CNN with an additional layer of neurons that estimates asymmetric causality in images, integrated as a causality map into the architecture.

## 5. Challenges and Future Prospects

Most research assumes IID data. Spatiotemporal data with strongly correlated values over time breaks this assumption, and building causal models for it is not trivial. Formulating an appropriate causal term for the loss function is also complex and often leads to hard optimization problems.

As future directions the report names knowledge-based attention layers that iteratively select relevant knowledge, and causal graphs combined with an embedding graph layer as input to Bayesian Neural Networks, which would model the uncertainty of predictions.

## 6. Conclusion

The report argues that causal prior knowledge can make DNNs less data-hungry and more robust, generalizable, and interpretable, and surveys the frameworks and methods available for incorporating it.

