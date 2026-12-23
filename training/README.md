# Reproduction notes

Use the commands in the main guide and a Windows installation of Python with NumPy and safetensors for tensor tests. Training used the H100. The runner for the final test is mild.py, adapted only to resolve paths within this archive and to default to phaseM. After rebuilding the projection, use the supplied blindD.json and run

~~~powershell
python -m modal run mild.py --models phaseM,phaseA,old,base --suite blindD
~~~

The frozen older adapter for the matched comparison is lab/old.gguf. The base case sets both adapter strengths to zero. The new attention adapter is in weights/anchor. The supplied GGUF projection is also available at ../model/opening.gguf. The two-stage default starts with 9 generated tokens, projection scale 1 and attention scale 0.495. The installed M configuration then sets those scales to 0.20 and 0.31. Only the model's own generated IDs extend the original user context. No input text is changed in these experiments. Accelerator and CPU outputs may differ despite the same seed. The fresh evaluation describes this build on its fixed test set and should not be interpreted as a general guarantee.

Other scripts are included for the experimental history. Older ablation runs require their own adapter weights and settings. Only the deployed model is packaged for full offline use after setup. No private credentials, cloud call handles, base weights, executables, third-party novel volumes or social posts are bundled.
