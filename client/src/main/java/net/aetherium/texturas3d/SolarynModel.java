package net.aetherium.texturas3d;

import net.minecraft.util.Identifier;
import software.bernie.geckolib.model.DefaultedEntityGeoModel;

public final class SolarynModel extends DefaultedEntityGeoModel<SolarynAnimatable> {
    public SolarynModel() {
        super(Identifier.of(AetheriumTexturas3DClient.MOD_ID, "solaryn"));
    }
}
