class RoadmapError(Exception):
    pass


class InvalidRoadmapPromptError(RoadmapError):
    pass


class RoadmapGenerationError(RoadmapError):
    pass


class RoadmapAuthenticationError(RoadmapError):
    pass
