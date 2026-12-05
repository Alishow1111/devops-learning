# Docker & Containers – Study Notes

## 1. What Are Containers?

**Containers** are lightweight, portable units that package an application with everything it needs to run, including code, runtime, libraries and dependencies.

### How Containers Work
- **Infrastructure:** Physical or virtual hardware.
- **Host OS:** Operating system running on the hardware.
- **Docker Engine:** Builds, runs and manages containers.
- **Containers:** Run individual applications with their required dependencies.

### Key Benefits
- **Portability:** Applications can run across different environments.
- **Isolation:** Applications don't interfere with each other.
- **Consistency:** Applications behave the same way across environments.
- **Efficiency:** Containers share the host OS kernel, making them lighter than virtual machines (VMs).

### Key Takeaway
Think of containers like shipping containers: everything an application needs is packaged together, making it easy to move and run in different environments.

**Remember:** Containers = Application + Dependencies + Isolation + Portability.

---

## 2. Benefits of Containers

### 1. Isolation
Each container has its own isolated environment, preventing applications from conflicting with each other.

*Example: One container can run Python 2.7 while another runs Python 3.8 without conflicts.*

### 2. Consistency
Applications run consistently across different environments, solving the **"works on my machine"** problem caused by differences in dependencies or configurations.

### 3. Efficiency
Containers share the host OS kernel, making them faster to start and less resource-intensive than virtual machines.

### 4. Enhanced Collaboration
Developers can share Docker images so everyone works with the same application, dependencies and environment. This also makes onboarding new developers easier.

### Key Takeaway
Containers provide isolation, consistency, efficiency and portability, making applications easier to develop, deploy and manage.

---

## 3. What Is Docker?

**Docker** is an open platform used to build, ship and run applications inside containers. It simplifies container management and deployment.

### Key Components

1. **Docker Engine:** The core service responsible for creating, running and managing containers using images and Dockerfiles.

2. **Docker Hub:** A repository for finding, downloading and sharing Docker images (similar to an App Store).

3. **Docker Compose:** A tool for defining and running applications that require multiple containers (e.g. a web server, database and cache).

### Key Takeaway
Docker simplifies building, deploying and managing containerised applications.

---

## 4. Images and Containers

### 1. Images
Immutable templates (snapshots) used to create containers. Once built, images don't change. To make changes, you recreate the image.

### 2. Containers
Running instances of images. They run the actual application and can be started, stopped and modified.

### 3. Dockerfile
A file containing instructions for building Docker images, such as:
- Which base image to use.
- Which files to copy.
- Which commands to run.

![alt text](image.png)

![alt text](image-1.png)

### Key Analogy
- **Image = Recipe**
- **Container = Finished Dish**
- **Dockerfile = Instructions for building the image**

### Key Takeaway
Dockerfiles build images, and images are used to create containers that run applications.

---

## 5. Containers vs Virtual Machines (VMs)

Both allow applications to run in isolated environments, but they work differently.

### 1. Virtual Machines (VMs)
- Run multiple operating systems on one physical machine.
- Use a **hypervisor** to create and manage VMs.
- Each VM has its own full guest OS, libraries and dependencies.
- Provide strong isolation but are resource-intensive.

### 2. Containers
- Run applications using the host OS kernel.
- Use the **Docker Engine** to manage containers.
- Each container has its own application and dependencies, but no separate guest OS.
- Lightweight, resource-efficient and quick to start.

### 3. Key Differences

| Feature | Virtual Machines | Containers |
|---|---|---|
| Startup | Minutes | Seconds |
| Resource Usage | Heavy | Lightweight |
| Isolation | Strong (separate OS) | Process-level |
| Portability | Less portable | Highly portable |
| Operating System | Each has its own guest OS | Share host OS kernel |

### 4. When to Use Each?

- **VMs:** When strong isolation or different operating systems are required.
- **Containers:** When lightweight, fast, scalable and portable environments are needed.

### Key Takeaway – Interview Answer

**VMs virtualise hardware and run separate operating systems, whereas containers share the host OS kernel and isolate applications at the process level.**

VMs offer stronger isolation but use more resources. Containers are lightweight, faster to start and more portable.