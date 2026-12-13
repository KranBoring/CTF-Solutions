# SageMath 10.10
FROM docker.io/sagemath/sagemath:10.10@sha256:310dfe23fc786f3a5a06a7b0387c60201ec79b32c0db941b7624505ee5edb565

# Run as root user
USER 0

# If you need to install packages, add these lines to freeze package versions and maintain reproducibility
ADD --chmod=0755 \
    --checksum=sha256:c125df9762b0c7233459087bb840c0e5dbfc4d9690ee227f1ed8994f4d51d2e0 \
    https://raw.githubusercontent.com/reproducible-containers/repro-sources-list.sh/v0.1.4/repro-sources-list.sh \
    /usr/local/bin/repro-sources-list.sh

RUN repro-sources-list.sh

# Install apt dependencies if needed
RUN DEBIAN_FRONTEND=noninteractive apt-get update \
    && apt-get install -y \
        python3 \
        socat \
        coreutils \
    && apt-get clean

WORKDIR /app
RUN chown -R 1000:1000 /app

# Copy challenge required files
COPY challenge.sage /app/.
COPY flag.txt /app/.

RUN sage -preparse challenge.sage

# The challenge runs as uid 1000, while the upstream Sage user is uid 1001.
RUN chmod o+x /home/sage /home/sage/sage
ENV DOT_SAGE=/tmp/.sage

CMD "socat -T ${TIMEOUT} TCP-LISTEN:1337,nodelay,reuseaddr,fork EXEC:\"/usr/bin/timeout -k 5 ${TIMEOUT} python3 challenge.sage.py\""
