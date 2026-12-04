#version 330

#moj_import <minecraft:fog.glsl>
#moj_import <minecraft:dynamictransforms.glsl>
#moj_import <minecraft:projection.glsl>
#moj_import <minecraft:sample_lightmap.glsl>

in vec3 Position;
in vec4 Color;
in vec2 UV0;
in ivec2 UV2;

uniform sampler2D Sampler2;

out float sphericalVertexDistance;
out float cylindricalVertexDistance;
out vec4 vertexColor;
out vec2 texCoord0;

out float shineOn;
out float shineT;
out vec2 shineRel;

void main() {
    vec4 shineBase = Color;
    shineOn = 0.0;
    shineT = -1.0;
    shineRel = vec2(0.0);
    if (abs(Color.g - 253.0 / 255.0) < 0.002 && abs(Color.b - 254.0 / 255.0) < 0.002) {
        shineOn = 1.0;
        shineBase = vec4(1.0, 1.0, 1.0, Color.a);
        float shineR = floor(Color.r * 255.0 + 0.5);
        shineT = shineR > 250.5 ? -1.0 : shineR / 250.0;
        vec2 shineWin = ceil(2.0 / vec2(abs(ProjMat[0][0]), abs(ProjMat[1][1])) - 0.01);
        vec2 shineTopLeft = floor((shineWin - vec2(176.0, 222.0)) * 0.5) + vec2(26.0, -52.0);
        shineRel = (Position.xy - shineTopLeft) / vec2(124.0, 67.0);
    }
    gl_Position = ProjMat * ModelViewMat * vec4(Position, 1.0);

    sphericalVertexDistance = fog_spherical_distance(Position);
    cylindricalVertexDistance = fog_cylindrical_distance(Position);
    vertexColor = shineBase * sample_lightmap(Sampler2, UV2);
    texCoord0 = UV0;
}
