#version 150

#moj_import <minecraft:fog.glsl>

in vec3 Position;
in vec4 Color;
in vec2 UV0;
in ivec2 UV2;

uniform sampler2D Sampler2;

uniform mat4 ModelViewMat;
uniform mat4 ProjMat;
uniform int FogShape;

out float vertexDistance;
out vec4 vertexColor;
out vec2 texCoord0;

uniform float GameTime;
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
        float shinePh = fract(GameTime * 300.0) / 0.4;
        shineT = shinePh < 1.0 ? shinePh : -1.0;
        vec2 shineWin = ceil(2.0 / vec2(abs(ProjMat[0][0]), abs(ProjMat[1][1])) - 0.01);
        vec2 shineTopLeft = floor((shineWin - vec2(176.0, 222.0)) * 0.5) + vec2(26.0, -52.0);
        shineRel = (Position.xy - shineTopLeft) / vec2(124.0, 67.0);
    }
    gl_Position = ProjMat * ModelViewMat * vec4(Position, 1.0);

    vertexDistance = fog_distance(Position, FogShape);
    vertexColor = shineBase * texelFetch(Sampler2, UV2 / 16, 0);
    texCoord0 = UV0;
}
