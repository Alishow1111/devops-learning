
# Containers Challenge

A small Flask application that stores a page-visit counter in Redis. Docker Compose runs the application, Redis, and an Nginx reverse proxy.

## Requirements

- Docker Engine or Docker Desktop
- Docker Compose v2 (`docker compose`)
- Ports `80` and `443` available on your machine (the app is served over HTTP on port `80`)

## Start the application

Run these commands from this project directory.

1. Create a local `.env` file for the Compose variables:

   ```dotenv
   REDIS_HOST=db
   REDIS_PORT=6379
   REDIS_DB=0
   ```

   The `.env` file is local configuration and is excluded from version control.

2. Build the images and start the services:

   ```sh
   docker compose up --build -d
   ```

3. Check that the services are running:

   ```sh
   docker compose ps
   ```

4. Open the application:

   - Welcome page: <http://localhost/>
   - Visit counter: <http://localhost/count>

   Refreshing `/count` increments the value stored in Redis.

To follow service logs, run `docker compose logs -f nginx web db`. Press `Ctrl+C` to stop following logs; this does not stop the containers.

## Docker setup

Compose starts three services on a private bridge network:

| Service | Image / build | Purpose |
| --- | --- | --- |
| `nginx` | `nginx:latest` | Publishes ports `80` and `443` and proxies HTTP requests to the `web` service. Its configuration is mounted read-only from `nginx/nginx.conf`. |
| `web` | `Dockerfile.backend` | Builds the Flask app from Python 3.9, installs `requirements.txt`, and runs `app.py` on container port `8080`. Compose starts three replicas. The app gets its Redis connection settings from the `.env` variables. |
| `db` | `Dockerfile.db` | Builds from Redis 6.2 and starts Redis with append-only persistence enabled. Redis data is persisted in the `db-data` named volume. |

The browser reaches the application through Nginx at `http://localhost`. The web container's port is exposed to the Compose network for Nginx; it is not mapped to a fixed host port.

`Dockerfile.backend` packages the Python dependencies and application files into the web image. `Dockerfile.db` supplies the Redis image and startup command. The Compose file builds both images, wires the services together, configures the environment, and declares a named volume called `db-data`.

The Compose file requests three `web` replicas through `deploy`; with the project's setup, `docker compose up` starts all three.

## Challenges

### Scaling Flask without a host-port conflict

When scaling Flask to three containers, assigning each container the same fixed host port (for example, `8080:8080`) causes startup failures such as:

```text
Bind for 0.0.0.0:8080 failed: port is already allocated
```

Only one container at a time can bind a given host IP and port. The solution is to keep Flask listening on its container port (`8080`) on the private Compose network and use Nginx as the host-facing entry point. Nginx publishes port `80` and proxies requests to the `web:8080` service address, so clients do not need to connect directly to each Flask replica. Compose networking lets Nginx reach the web service by its service name rather than by a fixed container IP.

This keeps host-port allocation at the proxy, while the Flask containers communicate internally. The general lesson is to plan port allocation and request routing alongside container scaling.

## Stop and clean up

Stop and remove the containers and network, keeping named volumes:

```sh
docker compose down
```

To also delete the named volume, use `docker compose down --volumes`. This removes volume data.

## Troubleshooting

- If Compose reports missing `REDIS_*` values, check that `.env` exists in this project directory and contains the three entries shown above.
- If the app is unreachable, check `docker compose ps` and `docker compose logs nginx web db`; make sure host port `80` is available.

For general container background, see [intro.md](intro.md). The original exercise description is in [challenge/README.md](challenge/README.md).
