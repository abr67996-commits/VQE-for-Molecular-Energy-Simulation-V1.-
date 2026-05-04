Molecular VQE Simulator (Prototype)
This repository contains a full-stack Molecular Variational Quantum Eigensolver (VQE) Simulator. Built as a technical "warm-up," the project establishes a robust data pipeline that bridges a modern web interface with quantum chemistry logic.

Project Overview
The core intent was to design a research-grade tool capable of running on standard hardware (8GB RAM) without the performance issues typically associated with heavy scientific computing. To ensure stability on Windows, the project currently uses a deterministic mathematical model to mimic molecular energy behavior. This keeps the system responsive with a near-zero CPU footprint, as seen in Screenshot 2026-05-04 151103.png.

Key Features
Asynchronous API: Built with FastAPI to handle concurrent simulation requests efficiently.

Persistent Storage: Every experiment is logged via SQLAlchemy and SQLite for long-term data integrity.

Hardware Optimized: Specifically tuned to run safely on systems with limited memory (8GB RAM).

Modern UI: A clean, responsive dashboard built with Tailwind CSS for real-time state management.

Prototype Status & Roadmap
This is a functional prototype. While the "plumbing" (API, database, and UI) is complete and production-ready, the physics engine currently uses a simplified model to avoid installation hurdles with local C++ drivers.

Future Goals:

IBM Quantum Integration: Connecting to the IBM Quantum Runtime to perform calculations on actual quantum processors.

Expanded Accuracy: Replacing mock formulas with high-fidelity lookup tables or optimized chemistry drivers.

Visualization: Adding 3D molecular rendering to the dashboard.

Tech Stack
Logic: Python / Qiskit

Backend: FastAPI / Uvicorn

Database: SQLAlchemy / SQLite

Frontend: HTML5 / Tailwind CSS