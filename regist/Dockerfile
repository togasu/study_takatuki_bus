# Raspberry Pi OS (Raspbian) ベースの Dockerfile for regist service
# 目的: sudo, ping, net-tools などを利用できるようにする

FROM debian:bullseye-slim

ENV DEBIAN_FRONTEND=noninteractive

# 必要パッケージをインストール
RUN apt-get update \
	&& apt-get install -y --no-install-recommends \
		sudo \
		iputils-ping \
		net-tools \
		iproute2 \
		dnsutils \
		ca-certificates \
		locales \
		procps \
	&& rm -rf /var/lib/apt/lists/*

# ping を実行できるよう setuid を付与
RUN if [ -f /bin/ping ]; then chmod u+s /bin/ping || true; fi \
	&& if [ -f /usr/bin/ping ]; then chmod u+s /usr/bin/ping || true; fi

# 非特権ユーザー pi を作り sudo 権限を与える
RUN useradd -m -s /bin/bash -G sudo -u 1000 pi \
	&& echo 'pi:raspberry' | chpasswd \
	&& echo 'pi ALL=(ALL) NOPASSWD:ALL' >> /etc/sudoers.d/90_pi_nopasswd \
	&& chmod 0440 /etc/sudoers.d/90_pi_nopasswd

WORKDIR /home/pi
USER pi
ENV HOME=/home/pi

# デフォルトの CMD は設定しない（docker-compose の command を使用）

# 注意:
# - ARM イメージを x86 ホストでビルド/実行する場合は QEMU 設定が必要です
# - ping 実行に NET_RAW ケイパビリティが必要な場合は docker-compose に cap_add: - NET_RAW を追加してください
