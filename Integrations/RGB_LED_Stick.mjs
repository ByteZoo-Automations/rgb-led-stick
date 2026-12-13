import { light, enumLookup, identify } from 'zigbee-herdsman-converters/lib/modernExtend';

// Constants
const effectLookup = {
    fade: 1,
    wipe: 2,
    flash: 3,
};

// Default Export
export default {
    zigbeeModel: ['RGBLEDStick'],
    model: 'RGBLEDStick',
    vendor: 'ByteZoo.com',
    description: 'RGB LED Stick Zigbee Device',
    extend: [
        light({ effect: false, powerOnBehavior: false, configureReporting: true }),
        enumLookup({
            name: 'effect',
            lookup: effectLookup,
            cluster: 'genMultistateOutput',
            attribute: 'presentValue',
            description: 'LED light effect',
            access: 'ALL',
        }),
        identify(),
    ],
};