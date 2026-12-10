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

## 6. Introduction to Docker Networking

**Docker Networking** allows containers to communicate with each other, share data and work together, whether they're running on the same machine or across multiple machines.

It is essential in DevOps, particularly when managing containerised applications and microservices.

### 1. Docker Network Types

Docker provides three main network types:

#### Bridge Network (Default)
- Default network mode for containers on the same host.
- Containers can communicate with each other using IP addresses.
- Provides isolation from the host's network.

#### Host Network
- Containers share the host machine's network directly.
- No network isolation between the container and host.
- Useful for applications that need direct access to the host network.

#### None Network
- Disables normal network connectivity.
- Container cannot communicate over a network.
- Useful when complete network isolation is required for security.

### 2. Important Docker Networking Commands

| Command | Purpose |
|---|---|
| `docker network ls` | Lists available Docker networks. |
| `docker network create` | Creates a new Docker network. |
| `docker network connect` | Connects a container to a network. |

### 3. Importance of Docker Networking in DevOps

- **Container Communication:** Allows containers to communicate and share data.
- **Microservices:** Enables independent services running in separate containers to communicate.
- **Security:** Provides control over how containers access networks.
- **Scalability:** Makes it easier to connect and scale services as applications grow.

### Key Takeaway

Docker networking allows containers to communicate efficiently and securely.

Remember the three main network types:

- **Bridge:** Containers communicate on the same host using an isolated network.
- **Host:** Container uses the host's network directly.
- **None:** Container has no normal network connectivity.

**Important Commands:** `docker network ls`, `docker network create` and `docker network connect`.

## 7. Introduction to Docker Compose

**Docker Compose** is a tool used to define and manage multi-container Docker applications. Instead of manually starting and stopping containers individually, Docker Compose allows you to manage all services together using a single YAML file.

### 1. Docker Compose YAML File

The `docker-compose.yml` file defines all the services an application needs, such as:
- **Images:** Which Docker images to use.
- **Ports:** Which ports to expose.
- **Services:** Which containers are required (e.g. web server, database and cache).
- **Networking:** How containers communicate with each other.

Think of the YAML file as a blueprint for your entire application environment.

### 2. Important Docker Compose Commands

| Command | Purpose |
|---|---|
| `docker compose up` | Creates and starts all services defined in the YAML file. |
| `docker compose down` | Stops and removes the containers and networks created by Compose. |

### 3. Key Features and Benefits

- **Simplified Management:** Start, stop and manage multiple containers together.
- **Single Configuration File:** Define your entire application stack in one YAML file.
- **Automatic Networking:** Docker Compose automatically creates a network so containers can communicate.
- **Efficiency:** Launch an entire multi-container application with a single command.

### 4. Example Use Case

An application might require three containers:
- **Web Server:** Runs the application.
- **Database:** Stores application data (e.g. MySQL).
- **Cache:** Stores frequently accessed data.

Docker Compose manages all three containers together, allowing them to work as one application.

### Key Takeaway

Docker Compose simplifies managing multi-container applications by defining all services in a single YAML file.

**Remember:** `docker compose up` starts your entire application stack, while `docker compose down` stops and removes it.

## 8. Why Is Docker Compose Important in DevOps?

Docker Compose is important in DevOps because it simplifies development, testing and collaboration by allowing teams to manage consistent multi-container environments.

### 1. Easier Development and Testing
- Quickly starts all required services (e.g. MySQL, Nginx and Redis) using a single command.
- Removes the need to manually configure each service.
- Makes it easier to replicate production environments locally for testing.

### 2. Consistency Across Environments
- Ensures developers, testers and CI/CD pipelines use the same environment.
- Reduces the **"works on my machine"** problem.
- Minimises bugs and errors caused by differences in configurations.

### 3. Enhanced Teamwork and Collaboration
- Allows developers to share the same environment and configurations.
- Docker Compose YAML files can be stored in version control alongside application code.
- New developers can clone the repository and run `docker compose up` to set up the entire development environment.
- Reduces onboarding time and integration issues.

### Key Takeaway

Docker Compose is important in DevOps because it:

- **Simplifies** development and testing.
- **Ensures consistency** across different environments.
- **Improves collaboration** by allowing teams to share configurations.

**Remember:** Docker Compose streamlines workflows, reduces errors and makes managing multi-container applications easier.

## 9. Docker Registries

A **Docker Registry** is a storage and distribution hub for Docker images. It stores images so they can be accessed, shared and deployed whenever needed.

Think of it as an online library where Docker images are stored rather than running as containers.

### 1. Types of Docker Registries

#### Public Registries
- Accessible to everyone.
- Allow users to share and download Docker images.
- Example: **Docker Hub** (also provides official images such as MySQL).

#### Private Registries
- Restricted access to authorised users.
- Allow control over who can access and manage images.
- Useful for storing sensitive or proprietary applications.
- Example: **AWS Elastic Container Registry (ECR)**.

### 2. Why Are Docker Registries Important in DevOps?

- **Simplified Deployment:** Images can be stored centrally and deployed across development, testing and production environments.
- **Collaboration:** Teams can access and share the same Docker images, regardless of location.
- **Consistency:** Ensures the exact same image is used across environments, reducing the "works on my machine" problem.

### 3. Typical Docker Registry Workflow

1. **Build:** Create a Docker image locally using a Dockerfile.
2. **Test:** Run a container from the image to ensure the application works correctly.
3. **Push:** Upload the image to a registry (e.g. AWS ECR).
4. **Pull:** Download the image from the registry into another environment.
5. **Deploy:** Use the image to run the application in staging or production.

This process can be automated using CI/CD pipelines.

### 4. AWS Elastic Container Registry (ECR)

**Amazon ECR** is AWS's managed private Docker registry service.

It allows you to:
- Store Docker images securely.
- Push images from your local machine to AWS.
- Pull images when deploying applications.
- Manage access to your images.

### Key Takeaway

Docker registries store and distribute Docker images, making them accessible for deployment across different environments.

**Remember:**
- **Docker Hub:** Public registry for sharing and downloading images.
- **AWS ECR:** Managed registry for securely storing and accessing images.
- **Push:** Upload an image to a registry.
- **Pull:** Download an image from a registry.

**DevOps Workflow:** Build → Test → Push → Pull → Deploy.

## 10. Important Docker Commands

A collection of essential Docker commands used to build, run, manage, inspect and remove Docker images, containers, networks and services.

### 1. Docker Information

| Command | Purpose |
|---|---|
| `docker --version` | Displays the installed Docker version. |
| `docker info` | Displays information about the Docker installation and system. |
| `docker help` | Displays available Docker commands. |

### 2. Managing Docker Images

| Command | Purpose |
|---|---|
| `docker images` | Lists all locally stored Docker images. |
| `docker pull <image>` | Downloads an image from a registry. |
| `docker build -t <name> .` | Builds an image using a Dockerfile in the current directory. |
| `docker rmi <image_id>` | Removes a Docker image. |
| `docker tag <image> <new_name>` | Creates a new tag for an image. |
| `docker inspect <image_id>` | Displays detailed information about an image. |
| `docker push <image>` | Uploads an image to a registry. |

### 3. Managing Docker Containers

| Command | Purpose |
|---|---|
| `docker ps` | Lists currently running containers. |
| `docker ps -a` | Lists all containers, including stopped ones. |
| `docker run <image>` | Creates and starts a container from an image. |
| `docker run -d <image>` | Runs a container in detached (background) mode. |
| `docker run -it <image>` | Runs a container interactively with a terminal. |
| `docker run -p 8080:80 <image>` | Maps host port 8080 to container port 80. |
| `docker start <container_id>` | Starts a stopped container. |
| `docker stop <container_id>` | Stops a running container. |
| `docker restart <container_id>` | Restarts a container. |
| `docker rm <container_id>` | Removes a stopped container. |
| `docker exec -it <container_id> bash` | Opens an interactive Bash terminal inside a running container. |
| `docker logs <container_id>` | Displays container logs. |
| `docker inspect <container_id>` | Displays detailed information about a container. |
| `docker stats` | Displays live resource usage of running containers. |

### 4. Docker Networking

| Command | Purpose |
|---|---|
| `docker network ls` | Lists available Docker networks. |
| `docker network create <name>` | Creates a new Docker network. |
| `docker network connect <network> <container>` | Connects a container to a network. |
| `docker network disconnect <network> <container>` | Disconnects a container from a network. |
| `docker network inspect <network>` | Displays detailed information about a network. |
| `docker network rm <network>` | Removes a Docker network. |

### 5. Docker Compose

| Command | Purpose |
|---|---|
| `docker compose up` | Creates and starts all services defined in the YAML file. |
| `docker compose up -d` | Starts all services in the background. |
| `docker compose down` | Stops and removes containers and networks created by Compose. |
| `docker compose ps` | Lists containers managed by Compose. |
| `docker compose logs` | Displays logs from Compose services. |
| `docker compose build` | Builds or rebuilds service images. |
| `docker compose restart` | Restarts Compose services. |
| `docker compose stop` | Stops running Compose services without removing them. |
| `docker compose pull` | Downloads the images required by Compose services. |

### 6. Docker Registries

| Command | Purpose |
|---|---|
| `docker login` | Logs into a Docker registry. |
| `docker logout` | Logs out of a Docker registry. |
| `docker pull <image>` | Downloads an image from a registry. |
| `docker push <image>` | Uploads an image to a registry. |
| `docker tag <image> <registry/image>` | Tags an image for a specific registry before pushing. |

### 7. Cleaning Up Docker Resources

| Command | Purpose |
|---|---|
| `docker system df` | Displays Docker disk usage. |
| `docker system prune` | Removes unused containers, networks, dangling images and build cache. |
| `docker system prune -a` | Removes all unused images, not just dangling ones, alongside other unused resources. |
| `docker image prune` | Removes dangling images. |
| `docker container prune` | Removes all stopped containers. |
| `docker volume prune` | Removes unused volumes. |

**Warning:** Prune commands permanently remove resources. Check what you are deleting before confirming.

---

### Key Commands to Remember

| Task | Command |
|---|---|
| List images | `docker images` |
| List running containers | `docker ps` |
| List all containers | `docker ps -a` |
| Build an image | `docker build -t <name> .` |
| Run a container | `docker run <image>` |
| Stop a container | `docker stop <container_id>` |
| Remove a container | `docker rm <container_id>` |
| Remove an image | `docker rmi <image_id>` |
| View logs | `docker logs <container_id>` |
| Access a container | `docker exec -it <container_id> bash` |
| Start Compose | `docker compose up -d` |
| Stop Compose | `docker compose down` |
| List networks | `docker network ls` |
| Push an image | `docker push <image>` |
| Pull an image | `docker pull <image>` |

### Key Takeaway

Understand the difference between managing **images, containers, networks and volumes**.

These commands form the foundation of everyday Docker usage and are particularly important for DevOps interviews and practical work.

# 11. Introduction to Kubernetes

**Kubernetes** is an open-source platform used to automate the deployment, scaling and management of containerised applications.

Think of Kubernetes as a **manager that controls and manages multiple Docker containers across different machines.**

While Docker helps you create and run containers, Kubernetes helps you manage hundreds or even thousands of containers efficiently.

### 1. What Is Kubernetes?

Kubernetes, often abbreviated as **K8s**, is a container orchestration platform.

It helps you:
- **Deploy applications:** Automatically deploy containers across multiple machines.
- **Scale applications:** Increase or decrease the number of containers depending on demand.
- **Self-healing:** Automatically restart failed containers or replace them when necessary.
- **Manage containers:** Monitor and manage containers across different machines.
- **Load balancing:** Distribute network traffic across application instances.

### 2. Why Is Kubernetes Important in DevOps?

As applications grow, managing containers manually becomes difficult and time-consuming.

Imagine an application running hundreds of containers across multiple servers. If one container crashes, someone would have to manually identify and fix the problem.

Kubernetes automates many of these tasks.

Its main benefits include:

- **Automation:** Reduces the need for manual container management.
- **High Availability:** Helps keep applications running even when containers or machines fail.
- **Scalability:** Automatically adjusts application capacity based on demand.
- **Self-Healing:** Detects failures and takes action to restore the desired application state.
- **Infrastructure Abstraction:** Allows developers to focus on their applications rather than managing individual machines.

### 3. How Does Kubernetes Work?

Think of Kubernetes as a central manager responsible for overseeing your containers.

For example:

1. You deploy an application using Kubernetes.
2. Kubernetes decides where the containers should run.
3. It monitors the containers to ensure they are running correctly.
4. If a container crashes, Kubernetes can automatically replace it.
5. If application traffic increases, Kubernetes can scale the application by running additional replicas.

This makes managing large applications much easier.

### 4. Kubernetes and Cloud Providers

Many cloud providers offer managed Kubernetes services, which make it easier to run Kubernetes without managing the entire underlying infrastructure yourself.

Examples include:

- **Amazon EKS:** Amazon's managed Kubernetes service on AWS.
- **Google GKE:** Google's managed Kubernetes service.
- **Azure AKS:** Microsoft's managed Kubernetes service.

These services simplify Kubernetes deployment and management in cloud environments.

### 5. Why Should You Learn Kubernetes as a DevOps Engineer?

Kubernetes is an important skill for modern DevOps engineers because many organisations use containerisation, microservices and cloud-native technologies.

As a DevOps engineer, you may be expected to:

- Deploy applications using Kubernetes.
- Manage containers across multiple servers.
- Scale applications based on demand.
- Monitor application health.
- Troubleshoot container failures.
- Work with cloud-based Kubernetes services.

Learning Kubernetes helps you develop the skills needed to manage applications in real-world production environments.

### Key Takeaway

Kubernetes takes container management to the next level by automating how containers are deployed, scaled and managed.

**Remember:**
- **Docker:** Used to build and run containers.
- **Kubernetes (K8s):** Used to orchestrate and manage containers.
- **Scaling:** Increasing or decreasing application capacity.
- **Self-Healing:** Automatically recovering from container failures.
- **Orchestration:** Coordinating and managing multiple containers.

**DevOps Workflow:**

Docker Build → Containerisation → Kubernetes Deployment → Scaling → Monitoring

**Important:** Docker and Kubernetes are not competitors. They solve different problems and work together. Docker helps package applications into containers, while Kubernetes helps manage those containers at scale.

# 12. Docker Swarm vs Kubernetes

**Docker Swarm** and **Kubernetes** are both container orchestration tools. They help manage, deploy and scale containers across multiple machines.

Understanding the differences between them helps you choose the right tool based on your project's requirements.

### 1. What Is Docker Swarm?

**Docker Swarm** is Docker's native container orchestration and clustering tool.

It is built into Docker, making it relatively easy to set up and use, especially if you are already familiar with Docker.

Docker Swarm is designed to be straightforward and is a good choice for smaller and less complex deployments.

Its main features include:

- **Easy Setup:** Simple to configure and start a Swarm cluster.
- **Docker Integration:** Works seamlessly with existing Docker environments.
- **Simplicity:** Easier to learn and manage compared to Kubernetes.
- **Limited Scalability Features:** Does not provide built-in automatic scaling based on resource utilisation in the same way Kubernetes does.
- **Docker API Dependency:** Primarily designed around the Docker ecosystem.

### 2. What Is Kubernetes?

**Kubernetes**, often abbreviated as **K8s**, is an open-source container orchestration platform originally developed by Google.

It has become an industry standard for managing containers at scale.

Unlike Docker Swarm, Kubernetes provides more advanced features, flexibility and scalability, making it suitable for large-scale enterprise applications.

Its main features include:

- **Auto Scaling:** Automatically increases or decreases application replicas based on demand.
- **Large Community:** Has a vast and active community with extensive documentation and support.
- **Advanced Management:** Provides powerful tools for managing complex containerised applications.
- **High Scalability:** Suitable for large-scale distributed applications.
- **Multiple Container Runtimes:** Supports different container runtimes through the Container Runtime Interface (CRI).

However, Kubernetes is more complex to learn and set up compared to Docker Swarm.

Cloud providers also offer managed Kubernetes services, such as:
- **Amazon EKS:** Kubernetes service on AWS.
- **Google GKE:** Kubernetes service on Google Cloud.
- **Azure AKS:** Kubernetes service on Microsoft Azure.

These managed services simplify Kubernetes cluster deployment and management.

### 3. Key Differences Between Docker Swarm and Kubernetes

| Feature | Docker Swarm | Kubernetes |
|---|---|---|
| Complexity | Easy to learn and use | More complex |
| Setup | Simple setup | More challenging setup |
| Auto Scaling | No built-in workload-based autoscaling | Built-in autoscaling capabilities |
| Community | Smaller community | Large and active community |
| Scalability | Suitable for smaller deployments | Suitable for large-scale deployments |
| Flexibility | More limited | Highly flexible |
| Docker Integration | Native Docker integration | Supports multiple container runtimes |
| Best For | Small and simple applications | Complex enterprise applications |

### 4. When Should You Use Docker Swarm?

Docker Swarm is a good choice when:

- You have a small application or project.
- You want a simple container orchestration solution.
- You are already familiar with Docker.
- You don't need advanced orchestration features.
- You want to get a cluster running quickly.

### 5. When Should You Use Kubernetes?

Kubernetes is a better choice when:

- You are managing large-scale applications.
- You need advanced orchestration capabilities.
- You require automatic scaling.
- You are working with microservices architecture.
- You need to manage containers across multiple machines.
- You are working in complex enterprise or cloud environments.

### Key Takeaway

Both Docker Swarm and Kubernetes are used for container orchestration, but they serve different needs.

**Remember:**

- **Docker Swarm:** Easier to set up, simpler to use and suitable for smaller deployments.
- **Kubernetes:** More powerful, flexible and scalable, making it suitable for complex enterprise applications.
- **Auto Scaling:** Kubernetes provides built-in workload-based autoscaling capabilities.
- **Community:** Kubernetes has a much larger ecosystem and community.

**Final Comparison:**

- Small and simple projects → Docker Swarm.
- Large and complex applications → Kubernetes.
- Need advanced scaling and orchestration → Kubernetes.

**Important:** The choice between Docker Swarm and Kubernetes depends on the project's requirements, infrastructure and complexity. Kubernetes is widely adopted in modern DevOps environments, so learning it is particularly valuable if you want to become a DevOps engineer.

# 13. Why Should You Use Orchestration Tools?

**Container orchestration tools** like Kubernetes and Docker Swarm help automate the deployment, management and scaling of containers across multiple machines.

As applications grow in complexity and scale, managing containers manually becomes increasingly difficult.

Orchestration tools solve this problem by automating many of the tasks involved in managing large numbers of containers.

### 1. Managing Large-Scale Applications

Modern applications often consist of multiple services running simultaneously across different environments.

Managing all these containers manually can become time-consuming and complicated.

Orchestration tools like Kubernetes and Docker Swarm help by:

- Managing large numbers of containers.
- Deploying containers across multiple machines.
- Automating container operations.
- Managing complex application environments.
- Ensuring applications run smoothly across different environments.

### 2. High Availability

**High Availability** means ensuring that an application remains accessible and operational, even when failures occur.

Orchestration tools continuously monitor the state of containers.

If a container fails, they can automatically restart or replace it to maintain application availability.

Benefits include:

- Reduced downtime.
- Automatic recovery from failures.
- Continuous application availability.
- Less need for manual intervention.

### 3. Automatic Scaling

Orchestration tools can help applications scale up or down depending on demand.

For example:

- **High Traffic:** More application replicas can be created to handle increased traffic.
- **Low Traffic:** The number of replicas can be reduced to save resources.

This helps maintain application performance while making efficient use of infrastructure resources.

### 4. Self-Healing

**Self-Healing** is the ability of orchestration tools to detect failures and automatically take corrective action.

For example:

1. A container running your application crashes.
2. The orchestration tool detects the failure.
3. It automatically restarts or replaces the failed container.
4. The application returns to its desired state.

This reduces downtime and eliminates the need for someone to manually fix every container failure.

### 5. Improved Resource Utilisation

Orchestration tools help distribute workloads across available infrastructure.

They can manage how containers use resources such as CPU and memory.

This helps organisations:

- Avoid unnecessary resource consumption.
- Distribute workloads efficiently.
- Reduce infrastructure costs.
- Improve overall application performance.

### 6. Simplified Deployment and Management

Orchestration tools automate many tasks that would otherwise require significant manual effort.

Instead of manually deploying, monitoring and managing individual containers, DevOps engineers can use orchestration tools to handle these operations.

This allows development teams to focus more on building and improving applications rather than managing infrastructure.

As a DevOps engineer, understanding Kubernetes is particularly important because you will need to work with Kubernetes commands, deploy applications, manage containers and troubleshoot issues in real-world environments.

### Key Takeaway

Container orchestration tools are essential in modern DevOps practices, particularly when managing large-scale and complex applications.

They provide the automation, scalability and reliability needed to run applications efficiently.

**Remember:**

- **Automation:** Automates container deployment and management.
- **High Availability:** Keeps applications running even when failures occur.
- **Automatic Scaling:** Increases or decreases application capacity based on demand.
- **Self-Healing:** Detects and recovers from container failures automatically.
- **Resource Utilisation:** Helps distribute workloads and use infrastructure efficiently.
- **Simplified Management:** Reduces the need for manual container management.

**Why Use Orchestration Tools?**

Without Orchestration → Manual Management → More Complexity → Greater Risk of Failure.

With Orchestration → Automation → Scalability → High Availability → Improved Reliability.

**Important:** Docker helps you build and run containers, while orchestration tools like Kubernetes and Docker Swarm help you manage containers at scale.

As a DevOps engineer, learning Kubernetes will help you automate deployments, manage complex applications and work confidently with modern cloud infrastructure.