FROM apache/spark:4.2.0-java17
USER root
RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 curl \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /opt/hadoop-conf
# Dodaci za čitanje iz Kafke i upis u PostgreSQL
RUN /opt/spark/bin/spark-submit \
      --conf spark.jars.ivy=/tmp/ivy \
      --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.2.0,org.postgresql:postgresql:42.7.4 \
      --class org.apache.spark.examples.SparkPi \
      /opt/spark/examples/jars/spark-examples_2.13-4.2.0.jar 1 \
    && cp -n /tmp/ivy/jars/*.jar /opt/spark/jars/ \
    && rm -rf /tmp/ivy
COPY config/core-site.xml /opt/hadoop-conf/core-site.xml
COPY config/spark-defaults.conf /opt/spark/conf/spark-defaults.conf
ENV HADOOP_CONF_DIR=/opt/hadoop-conf PYSPARK_PYTHON=python3
USER spark
