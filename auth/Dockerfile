# Raspberry Pi OS (Raspbian) ベースの Dockerfile for auth service
# 目的: sudo, ping, net-tools などを利用できるようにする

FROM debian:bullseye-slim

ENV DEBIAN_FRONTEND=noninteractive

# 必要パッケージをインストール
# - sudo: 管理者コマンド
# - iputils-ping: ping コマンド
# - net-tools: ifconfig など
# - iproute2, dnsutils: ネットワーク診断用ユーティリティ
# - ca-certificates/locales/procps: 基本的ユーティリティ
# - python3, python3-pip: Python とパッケージマネージャー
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
        python3 \
        python3-pip \
    && rm -rf /var/lib/apt/lists/*

# ping がコンテナ内で動くように setuid を付ける（実行時に追加のケイパビリティが必要な場合もあります）
# iputils-ping のバイナリ位置は /bin/ping または /usr/bin/ping のいずれかです。
RUN if [ -f /bin/ping ]; then chmod u+s /bin/ping || true; fi \
    && if [ -f /usr/bin/ping ]; then chmod u+s /usr/bin/ping || true; fi

# 非特権ユーザー pi を作り sudo 権限を与える（Raspberry Pi 実機の使用感に近づけるため）
RUN useradd -m -s /bin/bash -G sudo -u 1000 pi \
    && echo 'pi:raspberry' | chpasswd \
    && echo 'pi ALL=(ALL) NOPASSWD:ALL' >> /etc/sudoers.d/90_pi_nopasswd \
    && chmod 0440 /etc/sudoers.d/90_pi_nopasswd

WORKDIR /home/pi
USER pi
ENV HOME=/home/pi

# アプリケーションファイルをコピー
COPY --chown=pi:pi . /home/pi/app/
WORKDIR /home/pi/app

# Python の依存関係をインストール
RUN pip3 install --user --upgrade pip
RUN pip3 install --user -r requirements.txt

# Flask アプリケーションを起動するポートを公開
EXPOSE 8000

# Flask アプリケーションを起動
CMD ["python3", "main.py"]


