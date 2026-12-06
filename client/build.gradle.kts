plugins {
    id("fabric-loom")
}
base { archivesName.set(property("archives_base_name") as String) }
repositories {
    maven("https://maven.fabricmc.net/")
    maven("https://dl.cloudsmith.io/public/geckolib3/geckolib/maven/")
    mavenCentral()
}
dependencies {
    minecraft("com.mojang:minecraft:${property("minecraft_version")}")
    mappings("net.fabricmc:yarn:${property("yarn_mappings")}:v2")
    modImplementation("net.fabricmc:fabric-loader:${property("loader_version")}")
    modImplementation("net.fabricmc.fabric-api:fabric-api:${property("fabric_api_version")}")
    modImplementation("software.bernie.geckolib:geckolib-fabric-1.21.4:${property("geckolib_version")}")
}
java {
    toolchain.languageVersion.set(JavaLanguageVersion.of(21))
    withSourcesJar()
}
val generateAudioAssets = tasks.register<Exec>("generateAudioAssets") {
    val outputDirectory = layout.buildDirectory.dir("generated/audio-resources")
    inputs.file(rootProject.file("tools/generate_audio.py"))
    outputs.dir(outputDirectory)
    commandLine(
        "python3",
        rootProject.file("tools/generate_audio.py").absolutePath,
        outputDirectory.get().dir("assets/aetherium_texturas_3d/sounds").asFile.absolutePath
    )
}

val generateJadeWhisperfoxAtlas = tasks.register<Exec>("generateJadeWhisperfoxAtlas") {
    val outputDirectory = layout.buildDirectory.dir("generated/jade-whisperfox-resources")
    inputs.file(rootProject.file("tools/generate_jade_whisperfox_atlas.py"))
    inputs.file(rootProject.file("creatures/animals/jade_whisperfox/textures/jade_whisperfox.png"))
    outputs.dir(outputDirectory)
    commandLine(
        "python3",
        rootProject.file("tools/generate_jade_whisperfox_atlas.py").absolutePath,
        outputDirectory.get().asFile.absolutePath
    )
}

val generateKirinJadeAtlas = tasks.register<Exec>("generateKirinJadeAtlas") {
    val outputDirectory = layout.buildDirectory.dir("generated/kirin-jade-resources")
    inputs.file(rootProject.file("tools/generate_kirin_jade_atlas.py"))
    inputs.file(rootProject.file("creatures/animals/kirin_jade/textures/kirin_jade.png"))
    outputs.dir(outputDirectory)
    commandLine(
        "python3",
        rootProject.file("tools/generate_kirin_jade_atlas.py").absolutePath,
        outputDirectory.get().asFile.absolutePath
    )
}

val generateUmbrafangAtlas = tasks.register<Exec>("generateUmbrafangAtlas") {
    val outputDirectory = layout.buildDirectory.dir("generated/umbrafang-resources")
    inputs.file(rootProject.file("tools/generate_umbrafang_atlas.py"))
    outputs.dir(outputDirectory)
    commandLine(
        "python3",
        rootProject.file("tools/generate_umbrafang_atlas.py").absolutePath,
        outputDirectory.get().asFile.absolutePath
    )
}


val generateVanillaHostileBatch = tasks.register<Exec>("generateVanillaHostileBatch") {
    val outputDirectory = layout.buildDirectory.dir("generated/vanilla-hostile-resources")
    inputs.file(rootProject.file("tools/generate_vanilla_hostile_batch.py"))
    outputs.dir(outputDirectory)
    commandLine(
        "python3",
        rootProject.file("tools/generate_vanilla_hostile_batch.py").absolutePath,
        outputDirectory.get().asFile.absolutePath
    )
}

val generateDrakelingOnyxAtlas = tasks.register<Exec>("generateDrakelingOnyxAtlas") {\n    val outputDirectory = layout.buildDirectory.dir("generated/drakeling-onyx-resources")\n    inputs.file(rootProject.file("tools/generate_drakeling_onyx_atlas.py"))\n    inputs.file(rootProject.file("creatures/animals/drakeling_onyx/model.geo.json"))\n    outputs.dir(outputDirectory)\n    commandLine(\n        "python3",\n        rootProject.file("tools/generate_drakeling_onyx_atlas.py").absolutePath,\n        outputDirectory.get().asFile.absolutePath\n    )\n}\n\nval generateSkyrayAtlas = tasks.register<Exec>("generateSkyrayAtlas") {
    val outputDirectory = layout.buildDirectory.dir("generated/skyray-resources")
    inputs.file(rootProject.file("tools/generate_skyray_atlas.py"))
    outputs.dir(outputDirectory)
    commandLine(
        "python3",
        rootProject.file("tools/generate_skyray_atlas.py").absolutePath,
        outputDirectory.get().asFile.absolutePath
    )
}
val generateSolarynAtlas = tasks.register<Exec>("generateSolarynAtlas") {
    val outputDirectory = layout.buildDirectory.dir("generated/solaryn-resources")
    inputs.file(rootProject.file("tools/generate_solaryn_atlas.py"))
    outputs.dir(outputDirectory)
    commandLine(
        "python3",
        rootProject.file("tools/generate_solaryn_atlas.py").absolutePath,
        outputDirectory.get().asFile.absolutePath
    )
}

tasks.processResources {
    dependsOn(generateAudioAssets, generateSolarynAtlas, generateJadeWhisperfoxAtlas, generateKirinJadeAtlas, generateUmbrafangAtlas, generateSkyrayAtlas, generateDrakelingOnyxAtlas, generateVanillaHostileBatch)
    from(layout.buildDirectory.dir("generated/audio-resources"))
    from(layout.buildDirectory.dir("generated/solaryn-resources"))
    from(layout.buildDirectory.dir("generated/jade-whisperfox-resources"))
    from(layout.buildDirectory.dir("generated/kirin-jade-resources"))
    from(layout.buildDirectory.dir("generated/umbrafang-resources"))
    from(layout.buildDirectory.dir("generated/skyray-resources"))\n    from(layout.buildDirectory.dir("generated/drakeling-onyx-resources"))
    from(layout.buildDirectory.dir("generated/vanilla-hostile-resources"))
    inputs.property("version", project.version)
    filesMatching("fabric.mod.json") { expand("version" to project.version) }
    // The shared asset library is the source of truth; copy the Jade Fox resources into the runtime namespace.
    from(rootProject.file("creatures/animals/jade_whisperfox")) {
        include("model.geo.json")
        rename { "jade_whisperfox.geo.json" }
        into("assets/aetherium_texturas_3d/geo")
    }
    from(rootProject.file("creatures/animals/jade_whisperfox")) {
        include("animations.animation.json")
        rename { "jade_whisperfox.animation.json" }
        into("assets/aetherium_texturas_3d/animations")
    }
    from(rootProject.file("creatures/animals/kirin_jade")) {
        include("model.geo.json")
        rename { "kirin_jade.geo.json" }
        into("assets/aetherium_texturas_3d/geo")
    }
    from(rootProject.file("creatures/animals/kirin_jade")) {
        include("animations.animation.json")
        rename { "kirin_jade.animation.json" }
        into("assets/aetherium_texturas_3d/animations")
    }
    from(rootProject.file("creatures/animals/umbrafang")) {
        include("model.geo.json")
        rename { "umbrafang.geo.json" }
        into("assets/aetherium_texturas_3d/geo")
    }
    from(rootProject.file("creatures/animals/umbrafang")) {
        include("animations.animation.json")
        rename { "umbrafang.animation.json" }
        into("assets/aetherium_texturas_3d/animations")
    }
    from(rootProject.file("creatures/animals/solaryn")) {
        include("model.geo.json")
        rename { "solaryn.geo.json" }
        into("assets/aetherium_texturas_3d/geo")
    }
    from(rootProject.file("creatures/animals/solaryn")) {
        include("animations.animation.json")
        rename { "solaryn.animation.json" }
        into("assets/aetherium_texturas_3d/animations")
    }
    from(rootProject.file("creatures/animals/skyray")) {
        include("model.geo.json")
        rename { "skyray.geo.json" }
        into("assets/aetherium_texturas_3d/geo")
    }
    from(rootProject.file("creatures/animals/skyray")) {
        include("animations.animation.json")
        rename { "skyray.animation.json" }
        into("assets/aetherium_texturas_3d/animations")
    }
    from(rootProject.file("creatures/animals/drakeling_onyx")) {\n        include("model.geo.json")\n        rename { "drakeling_onyx.geo.json" }\n        into("assets/aetherium_texturas_3d/geo")\n    }\n    from(rootProject.file("creatures/animals/drakeling_onyx")) {\n        include("animations.animation.json")\n        rename { "drakeling_onyx.animation.json" }\n        into("assets/aetherium_texturas_3d/animations")\n    }\n    from(rootProject.file("creatures/animals/skyray_calf")) {
        include("model.geo.json")
        rename { "skyray_calf.geo.json" }
        into("assets/aetherium_texturas_3d/geo")
    }
    from(rootProject.file("creatures/animals/skyray_calf")) {
        include("animations.animation.json")
        rename { "skyray_calf.animation.json" }
        into("assets/aetherium_texturas_3d/animations")
    }
}
tasks.withType<JavaCompile>().configureEach {
    options.release.set(21)
    options.encoding = "UTF-8"
}
