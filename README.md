# 🚀 LeoSlurmDash

A vibe-coded web app to monitor SLURM experiments and track account usage/billing for the Leonardo CINECA HPC cluster. Built with Python and the uv runtime — designed to be easy to launch via uv tools ✨

## 🔑 Key features
- 🔍 Live dashboard for SLURM job status and queue metrics  
- 💳 Per-account usage and billing reports  
- 📈 Historical charts and CSV export  
- ⚡ Lightweight, extendable — implemented in Python

## 🧾 Requirements
- 🐍 [Astral UV](https://docs.astral.sh/uv/) 
- 🔒 Access to Leonardo CINECA SLURM (credentials / read access as required)  

## ▶️ Running
From a login node, while connected to Leonardo CINECA HPC cluster:

Launch directly from the repository using uvx:
```
uvx --from git+https://github.com/pasqualedem/LeoSlurmDash app
```
(If your uvx workflow requires an explicit `--from uvx` wrapper, adapt accordingly.)

Alternative: clone and run locally
```
git clone https://github.com/pasqualedem/LeoSlurmDash.git
cd LeoSlurmDash
uv sync
python main.py
```

## 🛠 Development
- ✨ Contributions: fork, branch, PR.  
- 🔧 Open to issues, feature requests, and extensions.

## 📬 Contact
For issues or feature requests, open an issue on the repository: https://github.com/pasqualedem/LeoSlurmDash
