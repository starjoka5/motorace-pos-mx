FROM public.ecr.aws/docker/library/odoo:19.0
USER root
RUN pip3 install --break-system-packages --target=/opt/fiscal satcfdi==26.12.1
ENV PYTHONPATH=/opt/fiscal:/opt/src
ADD core.tar /opt/src/
ADD oca.tar /opt/oca/
USER odoo
ENTRYPOINT ["python3","/opt/src/odoo-bin"]
