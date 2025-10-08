# Raspberry Pi OS (Raspbian) ベースの Dockerfile for yoyaku service
# 目的: 実機の初期インストールに近い基本ツール群をコンテナに整える

FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive

# 想定: 実機の "初期インストールされている" パッケージを全て同一にするのは難しいため
# 代表的でよく使われる基本ユーティリティ群をインストールします。
# 必要に応じて追加/削除してください。
RUN apt-get update \
	&& apt-get install -y --no-install-recommends \
		sudo \
		apt-utils \
		ca-certificates \
		locales \
		iputils-ping \
		net-tools \
		iproute2 \
		dnsutils \
		procps \
		less \
		vim-tiny \
		wget \
		curl \
		gnupg \
		lsb-release \
		usbutils \
		rsync \
		htop \
		file \
		man-db \
	&& rm -rf /var/lib/apt/lists/*

# ping バイナリに setuid をつけておく（必要に応じて実行時に NET_RAW を付与する方法も推奨）
RUN if [ -f /bin/ping ]; then chmod u+s /bin/ping || true; fi \
	&& if [ -f /usr/bin/ping ]; then chmod u+s /usr/bin/ping || true; fi

# 非特権ユーザー pi を作成し、実機の使用感に近づける
RUN useradd -m -s /bin/bash -G sudo -u 1000 pi \
	&& echo 'pi:raspberry' | chpasswd \
	&& echo 'pi ALL=(ALL) NOPASSWD:ALL' >> /etc/sudoers.d/90_pi_nopasswd \
	&& chmod 0440 /etc/sudoers.d/90_pi_nopasswd

WORKDIR /home/pi
USER pi
ENV HOME=/home/pi

# Install Python3 / pip and build dependencies for mod_wsgi
USER root
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        python3 \
        python3-pip \
        python3-dev \
        build-essential \
        apache2 \
        apache2-dev \
        libapache2-mod-wsgi-py3 \
    && rm -rf /var/lib/apt/lists/*

# Enable Apache modules
RUN a2enmod wsgi \
    && a2enmod ssl \
    && a2enmod rewrite \
    && a2enmod headers

# Copy Apache configuration
COPY apache-yoyaku.conf /etc/apache2/sites-available/yoyaku.conf

# Create SSL certificate directory (certificates should be mounted or copied separately)
RUN mkdir -p /etc/ssl/versear-certs

# Enable the site and disable default
RUN a2ensite yoyaku.conf && a2dissite 000-default.conf

# Switch back to pi user for app files
USER pi

# Copy app files and install python requirements if present
COPY --chown=pi:pi requirements.txt /home/pi/requirements.txt
RUN if [ -f /home/pi/requirements.txt ]; then \
        python3 -m pip install --user --upgrade pip setuptools wheel && \
        python3 -m pip install --user -r /home/pi/requirements.txt || true; \
    fi

# Copy application code
COPY --chown=pi:pi . /home/pi/

# Switch back to root for final setup
USER root

# Ensure the start script is executable
RUN chmod +x /home/pi/first_student.sh

# Change ownership of web directory to www-data for Apache
RUN chown -R www-data:www-data /home/pi

ENV PATH="$PATH:/home/pi/.local/bin"

# Start Apache in foreground
EXPOSE 80 443
CMD ["apache2ctl", "-D", "FOREGROUND"]

# コンテナ内で systemd を起動する想定ではありません（複雑になるため）。
# 実機と完全一致させたい場合は実機イメージの展開や systemd 対応イメージの使用を検討してください。

# ビルド時・実行時の注意:
# - x86 ホストで ARM イメージをビルド/実行する場合は QEMU の設定が必要です。
# - ping が動かない場合は docker-compose に cap_add: - NET_RAW を付与してください。
