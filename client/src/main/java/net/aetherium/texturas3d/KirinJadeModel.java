package net.aetherium.texturas3d;

import net.minecraft.util.Identifier;
import software.bernie.geckolib.model.DefaultedEntityGeoModel;

/** GeckoLib model for the Kirin Jade mount; identity is supplied by Paper. */
public final class KirinJadeModel extends DefaultedEntityGeoModel<KirinJadeAnimatable> {
    public KirinJadeModel() {
        super(Identifier.of(AetheriumTexturas3DClient.MOD_ID, "kirin_jade"));
    }
}
