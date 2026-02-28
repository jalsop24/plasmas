from plasmas.config import EngineType
from plasmas.particle import Config as ParticleConfig
from plasmas.particle import Engine as ParticleEngine
from plasmas.registry import Registry
from plasmas.simple import Config as SimplePlasmaConfig
from plasmas.simple import ZeroDimensionalPlasma

registry = Registry()

registry.register_engine(
    EngineType.PARTICLE,
    engine_class=ParticleEngine,
    config_class=ParticleConfig,
)

registry.register_engine(
    EngineType.SIMPLE_PLASMA,
    engine_class=ZeroDimensionalPlasma,
    config_class=SimplePlasmaConfig,
)
