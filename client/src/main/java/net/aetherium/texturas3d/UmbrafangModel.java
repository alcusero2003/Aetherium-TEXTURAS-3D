package net.aetherium.texturas3d;

import net.minecraft.util.Identifier;
import software.bernie.geckolib.model.DefaultedEntityGeoModel;

public final class UmbrafangModel extends DefaultedEntityGeoModel<UmbrafangAnimatable> {
    public UmbrafangModel() {
        super(Identifier.of(AetheriumTexturas3DClient.MOD_ID, "umbrafang"));
    }
}
