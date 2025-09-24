export interface RawTest {
    testName: string;
    result: string;
    units: string;
    referenceRange: string;
}

export interface NormalizedTest {
    name: string;
    value: string;
    unit: string;
    normalRange: string;
}

export interface Summary {
    patientName: string;
    reportDate: string;
    tests: NormalizedTest[];
    overallAssessment: string;
}