# When choosing the base image, especially for pwn challenges, make sure that you pin your image tag
# with a sha hash - that is the only way to ensure that the environment will be the same for the player
# locally and remote (even if some time passes between challenge development and challenge release)
FROM ubuntu:24.04@sha256:b359f1067efa76f37863778f7b6d0e8d911e3ee8efa807ad01fbf5dc1ef9006b

# If you need to install packages, add these lines to freeze package versions and maintain reproducibility
ADD --chmod=0755 --checksum=sha256:c125df9762b0c7233459087bb840c0e5dbfc4d9690ee227f1ed8994f4d51d2e0 \
    https://raw.githubusercontent.com/reproducible-containers/repro-sources-list.sh/v0.1.4/repro-sources-list.sh \
    /usr/local/bin/repro-sources-list.sh
RUN repro-sources-list.sh

RUN apt-get update && apt-get install -y python3 python3-flask python3-flask-sqlalchemy python3-psycopg2 gunicorn

WORKDIR /app
COPY app.py db.py app_token.py .
COPY templates templates
ENTRYPOINT [ "gunicorn", "--workers", "1", "--bind", "0.0.0.0:8000", "app:app"]
