"""BootOptimizer Engine"""
import json

class BootOptimizer:
    SERVICES={
        "sshd":{"priority":10,"required":True,"description":"SSH access"},
        "pineapd":{"priority":5,"required":True,"description":"Pineapple daemon"},
        "nginx":{"priority":15,"required":True,"description":"Web interface"},
        "cron":{"priority":20,"required":False,"description":"Scheduled tasks"},
        "syslog":{"priority":25,"required":False,"description":"System logging"},
    }
    
    def analyze_boot(self):
        total=len(self.SERVICES)
        required=sum(1 for s in self.SERVICES.values() if s["required"])
        optional=total-required
        return {"total_services":total,"required":required,"optional":optional,
                "optimization_potential":f"{optional} services can be delayed/disabled"}
    
    def optimize_sequence(self):
        return sorted(self.SERVICES.items(),key=lambda x:x[1]["priority"])
    
    def estimate_savings(self,disabled_services):
        saved=len([s for s in disabled_services if s in self.SERVICES and not self.SERVICES[s]["required"]])
        return {"disabled":saved,"estimated_boot_reduction_seconds":saved*2}
