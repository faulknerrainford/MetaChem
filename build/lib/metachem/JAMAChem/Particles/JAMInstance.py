instance_tracking = {}

class JAMInstance(object):

    def __init__(self, particle, position):
        self.particle = particle
        self.position = position
        if self.particle not in instance_tracking:
            instance_tracking[self.particle] = 0
        else:
            instance_tracking[self.particle] += 1
        self.id = instance_tracking[self.particle]
        pass
