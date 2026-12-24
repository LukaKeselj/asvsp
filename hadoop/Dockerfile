FROM apache/hadoop:3.5.0
USER root
RUN mkdir -p /hadoop/dfs/name /hadoop/dfs/data && chown -R hadoop:hadoop /hadoop
COPY --chown=hadoop:users config/ /opt/hadoop/etc/hadoop/
USER hadoop
ENTRYPOINT ["/usr/local/bin/dumb-init", "--", "/opt/starter.sh"]
