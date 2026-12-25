import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS} from '@gltf-transform/extensions';import {weld,meshopt,prune,dedup} from '@gltf-transform/functions';import {MeshoptEncoder} from 'meshoptimizer'
await MeshoptEncoder.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder})
const [,,i,o]=process.argv,d=await io.read(i);for(const n of d.getRoot().listNodes()){const m=n.getMesh();if(m)n.setMesh(null).addChild(d.createNode().setMesh(m))}
await d.transform(weld(),dedup({propertyTypes:['Accessor','Material']}),prune({keepAttributes:true}),meshopt({encoder:MeshoptEncoder,level:'medium',quantizePosition:14}));await io.write(o,d)
