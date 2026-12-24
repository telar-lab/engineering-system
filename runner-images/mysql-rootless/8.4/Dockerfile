FROM public.ecr.aws/docker/library/mysql:8.4@sha256:40cbe63f35f4ebcf8261d4bf3eceabce8a7d0043fef38b36315206a0c91a60ea

# Keep the original binary and provide an alternate executable path.
RUN install -m 0755 /usr/sbin/mysqld \
    /usr/local/sbin/telar-mysqld

# The official entrypoint continues to invoke "mysqld".
# This wrapper supplies the original installation paths.
RUN printf '%s\\n' \
    '#!/bin/sh' \
    'exec /usr/local/sbin/telar-mysqld \\' \
    '  --basedir=/usr \\' \
    '  --lc-messages-dir=/usr/share/mysql-8.4 \\' \
    '  --plugin-dir=/usr/lib64/mysql/plugin \\' \
    '  "$@"' \
    > /usr/local/bin/mysqld \
    && chmod 0755 /usr/local/bin/mysqld
