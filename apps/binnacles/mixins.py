class BinnacleMixin(object):
    def generate_binnacle_report(self, log, table_name, user):
        from .models import Binnacle
        binnacle_entry = Binnacle.objects.create(
            log=log,
            table_name=table_name,
            user=user
        )
        return binnacle_entry

    def post(self, request, *args, **kwargs):
        self.generate_binnacle_report(
            log=f"Updated catalog with ID {self.get_object().id}",
            table_name="Catalog",
            user=request.user
        )
        return super().post(request, *args, **kwargs)