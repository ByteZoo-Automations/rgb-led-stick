import zigpy.types as t
from zhaquirks.builder import QuirkBuilder
from zigpy.zcl.clusters.general import MultistateOutput

EFFECT_ENDPOINT = 11


# ZHA quirk (v2) for the RGB LED Stick Zigbee Device
class EffectType(t.enum16):

    Fade = 1
    Wipe = 2
    Flash = 3


(
    QuirkBuilder("ByteZoo.com", "RGBLEDStick")
    .enum(
        attribute_name=MultistateOutput.AttributeDefs.present_value.name,
        enum_class=EffectType,
        cluster_id=MultistateOutput.cluster_id,
        endpoint_id=EFFECT_ENDPOINT,
        translation_key="effect",
        fallback_name="Effect",
    )
    .add_to_registry()
)
