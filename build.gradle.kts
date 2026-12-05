plugins {
    id("fabric-loom") version "1.9.2" apply false
}
allprojects {
    group = property("maven_group") as String
    version = property("mod_version") as String
}
