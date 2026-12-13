################
# Compile Go    #
################
FROM docker.io/library/golang:1.26.8-bookworm AS builder
WORKDIR /build
COPY go.mod ./
COPY challenge.go ./
RUN go mod tidy \
    && CGO_ENABLED=0 GOOS=linux GOARCH=amd64 \
       go build -trimpath -ldflags="-s -w" -o /out/challenge .

################
# Alpine 3.21.3 #
################
FROM docker.io/library/alpine@sha256:a8560b36e8b8210634f77d9f7f9efd7ffa463e380b75e2e74aff4511df3ef88c
WORKDIR /app

COPY --from=builder /out/challenge /app/challenge
COPY --chown=1337:1337 vk.hex /app/vk.hex
COPY --chown=1337:1337 flag.txt /flag.txt
COPY entrypoint.sh /app/entrypoint.sh
RUN ln -s /flag.txt /app/flag.txt \
    && chmod 0555 /app/challenge /app/entrypoint.sh

EXPOSE 1337
USER 1337:1337
SHELL ["/bin/sh", "-c"]
CMD ["/app/entrypoint.sh"]
