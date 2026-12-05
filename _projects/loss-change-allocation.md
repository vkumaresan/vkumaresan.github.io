---
title: Loss Change Allocation
status: "2019"
summary: Replicated a paper that splits training loss down to individual parameters, to see which ones actually learn.
stack: [TensorFlow, Interpretability]
repo: https://github.com/vkumaresan/LCA
featured: true
order: 2
---

<!-- DRAFT COPY: a short version for now; expand when you revisit LCA. -->

A class project from grad school, replicating Uber Research's [LCA paper](https://arxiv.org/abs/1909.01440). Instead of watching a single loss number go down, Loss Change Allocation breaks each training step's change in loss down by parameter, so you can see which parameters helped, which hurt, and which layers were quietly going backwards while the model as a whole improved.

We rebuilt the workflow so LCA could be computed during training rather than as a separate pass, tried it on MNIST and on diabetic retinopathy images, and wired the plots into TensorBoard.

{% assign lca_post = site.posts | where_exp: "p", "p.title contains 'Loss Change Allocation'" | first %}The full write-up is in [the original post]({{ lca_post.url | relative_url }}). I plan to come back to this and look at it alongside today's interpretability work.
