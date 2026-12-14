"""All decisions in delivered frames. The music clock and the scene clock are independent."""
from pathlib import Path
from bisect import bisect_right
OFFSET=.79367
def beat(n):return round((.42713+.35928*n)*60)
# Framing a shot with another number in the first column means it shares a camera.
CUES=[(1,0),(2,56),(3,beat(8)),(4,beat(20)),(5,beat(24)),(6,beat(32)),(7,beat(36)),(8,beat(40)),(9,beat(44)),(10,beat(48)),(11,beat(52)),(12,beat(54)),(13,beat(55)),(14,beat(56)),(15,beat(60)),(16,beat(61)),(17,beat(62)),(18,beat(64)),(20,beat(67)),
 (21,beat(72)),(22,beat(74)),(23,beat(77)),(24,beat(80)),(25,beat(82)),(26,beat(84)),(27,beat(86)),(28,beat(88)),(29,beat(95)),(30,beat(97)),(31,beat(101)),(32,beat(104)),(33,beat(109)),(34,beat(111)),(36,beat(115)),(38,beat(118)),
 (40,2612),(49,3302),(50,beat(160)),(51,beat(164)),(52,beat(168)),(53,beat(170)),(54,beat(172)),(55,beat(177)),(56,beat(179)),(57,beat(182)),
 (58,beat(184)),(59,beat(187)),(60,beat(190)),(61,beat(193)),(62,beat(195)),(63,beat(200)),(64,beat(205)),(65,beat(210)),(66,beat(215)),(67,beat(220)),
 (68,beat(224)),(69,beat(228)),(70,beat(233)),(71,beat(237)),(72,beat(242)),(73,beat(247.5)),(74,beat(248)),(75,beat(250)),(76,beat(253)),(77,beat(255)),(78,beat(258)),(79,beat(260)),(80,beat(264)),(82,beat(269)),(83,beat(273)),(84,beat(276)),(85,beat(280)),(86,beat(285)),(87,beat(289)),(88,beat(294)),(89,beat(296)),(90,beat(303)),(91,beat(308)),(92,6758),(93,6792)]
S,FR=zip(*CUES)
AT=dict(CUES)
def shot(i):return S[bisect_right(FR,i)-1]
