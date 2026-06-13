class TheftDetector:

    def check_theft(self, speed, inside_zone):

        if not inside_zone:
            return "GEOFENCE BREACH"

        if speed > 40:
            return "HIGH SPEED MOVEMENT"

        return "NORMAL"