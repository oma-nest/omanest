# syntax=docker/dockerfile:1
FROM rust:1.100.1-bookworm AS build
WORKDIR /src
COPY --from=client_source Cargo.toml Cargo.lock ./
COPY --from=client_source crates ./crates
RUN cargo test --workspace --locked && cargo build --release --locked

FROM python:3.13-slim-bookworm
RUN groupadd -g 11001 parent && useradd -u 11001 -g parent -d /state/parent parent \
 && groupadd -g 11002 a && useradd -u 11002 -g a -d /state/a a \
 && groupadd -g 11003 b && useradd -u 11003 -g b -d /state/b b \
 && groupadd -g 11004 relay && useradd -u 11004 -g relay relay \
 && mkdir -m 755 /state \
 && install -d -m 700 -o parent -g parent /state/parent \
 && install -d -m 700 -o a -g a /state/a \
 && install -d -m 700 -o b -g b /state/b
COPY --from=build /src/target/release/omanest /usr/local/bin/omanest
COPY relay.py scenario.py /harness/
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
USER relay
ENTRYPOINT ["python3", "/harness/relay.py"]
